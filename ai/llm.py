"""
LLM setup: wraps Google Gemini via langchain-google-genai.
"""
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def get_llm(model_name: str = "gemini-2.5-flash", temperature: float = 0.3):
    """
    Returns a configured ChatGoogleGenerativeAI instance.
    Reads GOOGLE_API_KEY from the environment (.env file).
    """
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key or api_key == "your_gemini_api_key_here":
        raise ValueError(
            "GOOGLE_API_KEY is not set. Add your Gemini API key to the .env file."
        )

    return ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        temperature=temperature,
    )
