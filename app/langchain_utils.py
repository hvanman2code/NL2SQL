import os
from operator import itemgetter

import streamlit as st
from langchain.chains import create_sql_query_chain
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_community.tools.sql_database.tool import QuerySQLDataBaseTool
from langchain_community.utilities.sql_database import SQLDatabase
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import (
    ChatPromptTemplate,
    FewShotChatMessagePromptTemplate,
    MessagesPlaceholder,
)
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI

from examples import get_example_selector
from prompts import answer_prompt, example_prompt
from table_details import get_table_details, table_chain as select_table


@st.cache_resource
def get_chain():
    """Creates and caches the main LangChain runnable for NL2SQL querying."""
    db_user = os.getenv("db_user", "root")
    db_password = os.getenv("db_password", "")
    db_host = os.getenv("db_host", "localhost")
    db_port = os.getenv("db_port", "3306")
    db_name = os.getenv("db_name", "sql_sample_db")
    gemini_key = os.getenv("GEMINI_API_KEY")

    db_uri = f"mysql+pymysql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
    db = SQLDatabase.from_uri(db_uri)

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", google_api_key=gemini_key, temperature=0
    )

    example_selector = get_example_selector()

    few_shot_prompt = FewShotChatMessagePromptTemplate(
        example_prompt=example_prompt,
        example_selector=example_selector,
        input_variables=["input", "top_k"],
    )

    final_prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a MySQL expert. Given an input question, create a syntactically correct MySQL query to run.\n\nHere is the relevant table info: {table_info}\n\nBelow are examples of questions and corresponding SQL queries.",
            ),
            few_shot_prompt,
            MessagesPlaceholder(variable_name="messages"),
            ("human", "{input}"),
        ]
    )

    table_details = get_table_details()

    generate_query = create_sql_query_chain(llm, db, final_prompt)
    execute_query = QuerySQLDataBaseTool(db=db)
    rephrase_answer = answer_prompt | llm | StrOutputParser()

    chain = (
        RunnablePassthrough.assign(table_details=lambda x: table_details)
        | RunnablePassthrough.assign(table_names_to_use=select_table)
        | RunnablePassthrough.assign(query=generate_query).assign(
            result=itemgetter("query") | execute_query
        )
        | rephrase_answer
    )

    return chain


def create_history(messages):
    """Creates a chat history object from a list of user/assistant message dicts."""
    history = ChatMessageHistory()
    for message in messages:
        if message["role"] == "user":
            history.add_user_message(message["content"])
        else:
            history.add_ai_message(message["content"])
    return history


def invoke_chain(question, messages):
    """Invokes the NL2SQL LangChain pipeline with question and conversation history."""
    chain = get_chain()
    history = create_history(messages)
    response = chain.invoke(
        {"question": question, "top_k": 3, "messages": history.messages}
    )
    history.add_user_message(question)
    history.add_ai_message(response)
    return response
