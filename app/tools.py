from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool

from app.config import llm


@tool
def generate_document(request: str) -> str:
    """
    Generate a structured business document based on the user's request.
    """

    prompt = ChatPromptTemplate.from_template("""
    You are a professional business document writer.

    Generate a well-structured business document based on the user's request.

    Include:
    - Title
    - Introduction
    - Main Content
    - Conclusion

    User Request:
    {request}
    """)

    chain = prompt | llm

    response = chain.invoke(
        {
            "request": request
        }
    )

    return response.content


@tool
def generate_assumptions(request: str) -> str:
    """
    Generate reasonable assumptions when the user's request is missing information.
    """

    prompt = ChatPromptTemplate.from_template("""
    The user's request may have missing details.

    Generate reasonable business assumptions.

    Return only bullet points.

    User Request:
    {request}
    """)

    chain = prompt | llm

    response = chain.invoke(
        {
            "request": request
        }
    )

    return response.content