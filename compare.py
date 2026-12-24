import time
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from dotenv import load_dotenv
load_dotenv()

models = {
 "Large Groq": ChatGroq(model="openai/gpt-oss-120b", temperature=0),
 "Small Groq": ChatGroq(model="openai/gpt-oss-20b", temperature=0),
 "Ollama Local": ChatOllama(model="llama3.2:1b", temperature=0),
}
prompts = ["What is BFSI in 2 lines?", "What is 27*14?", "Write a haiku on monsoon"]

for name, llm in models.items():
    print("\n===", name, "===")
    for p in prompts:
        start = time.time()
        ans = llm.invoke(p).content
        print(f"\nQ: {p}\nTime: {time.time()-start:.2f}s\n{ans[:300]}")