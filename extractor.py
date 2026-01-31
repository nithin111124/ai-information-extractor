import os
import json
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate



# --------------------------------------------------
# Load environment variables
# --------------------------------------------------
load_dotenv()

# --------------------------------------------------
# Initialize LLM (Gemini)
# --------------------------------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    temperature=0
)

# --------------------------------------------------
# Prompt template
# --------------------------------------------------
prompt = PromptTemplate(
    input_variables=["text"],
    template="""
You are an information extraction system.

From the given text, do the following:
1. Identify the domain (education, finance, healthcare, etc.)
2. Extract key entities present in the text

Return the response STRICTLY in valid JSON format:
{
  "domain": "<domain>",
  "entities": {
    "<key>": "<value>"
  }
}

Text:
{text}
"""
)

# --------------------------------------------------
# Create LangChain chain
# --------------------------------------------------
chain = prompt | llm

# --------------------------------------------------
# Core extraction function
# --------------------------------------------------
def extract_info(text: str) -> dict:
    """
    Takes raw text input and returns extracted
    domain and entities as a dictionary.
    """

    response = chain.invoke({"text": text})

    # LangChain returns output inside "text"
    output_text = response["text"]

    # Convert string JSON to Python dict
    return json.loads(output_text)