import os
from operator import itemgetter
from typing import List

import pandas as pd
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.pydantic_v1 import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI

# Initialize Gemini LLM using GEMINI_API_KEY environment variable
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.environ.get("GEMINI_API_KEY"),
    temperature=0
)

@st.cache_data
def get_table_details():
    """Reads database table descriptions from CSV file."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "database_table_descriptions.csv")
    table_description = pd.read_csv(csv_path)

    table_details = ""
    for _, row in table_description.iterrows():
        table_details += f"Table Name: {row['Table']}\nTable Description: {row['Description']}\n\n"

    return table_details


class Table(BaseModel):
    """Table structure representation for LLM table selection."""
    name: List[str] = Field(description="List of table names in SQL database.")


def get_tables(table_response: Table) -> List[str]:
    """Extracts the list of table names from structured LLM output."""
    return table_response.name


table_details = get_table_details()

table_details_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """Return the names of ALL the SQL tables that MIGHT be relevant to the user question.
The tables are:

{table_details}

Remember to include ALL POTENTIALLY RELEVANT tables, even if you're not sure that they're needed.""",
        ),
        ("human", "{question}"),
    ]
)

table_chain = (
    {"question": itemgetter("question"), "table_details": itemgetter("table_details")}
    | table_details_prompt
    | llm.with_structured_output(Table)
    | get_tables
)
