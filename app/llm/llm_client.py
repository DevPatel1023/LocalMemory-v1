import os

from dotenv import load_dotenv
from ollama import chat
from groq import Groq

load_dotenv()

def llm_client(
        messages: list[dict],
        provider: str = "groq",
        model: str | None = None
        ) -> str:

    if provider == "groq":

        api_key = os.getenv("LLM_API_KEY")

        if not api_key:
            raise ValueError("LLM_API_KEY is missing from .env")

        client = Groq(api_key=api_key)
    
        response = client.chat.completions.create(
        model=model or "openai/gpt-oss-120b",
        messages=messages
        )

        return response.choices[0].message.content

    elif provider == "ollama":

        response = chat (
            model= model or "phi3:latest",
            messages=messages
        )

        return response.message.content

    else: 
        raise ValueError(f"Unsupported LLM Provider:{provider}")

    
    

