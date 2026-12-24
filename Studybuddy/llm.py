import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

def get_llm(temperature=0.3):
    if os.getenv("LLM_PROVIDER") == "ollama":
        return ChatOllama(model="llama3.2:1b", temperature=temperature)
    return ChatGroq(model="openai/gpt-oss-20b", temperature=temperature)
