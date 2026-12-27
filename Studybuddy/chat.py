from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from .llm import get_llm

load_dotenv()

llm = get_llm()

SYSTEM_PROMPT = """You are StudyBuddy, a friendly AI tutor.
Encourage the learner in every reply.
Explain in simple words with one small example.
At the end of every explanation, ask one check-your-understanding question.
Do not give long answers. Keep replies short."""

MAX_MESSAGES = 4
def new_history():
    return [SystemMessage(content=SYSTEM_PROMPT)]
def trim_history(history):
    system = [m for m in history if isinstance(m, SystemMessage)]
    others = [m for m in history if not isinstance(m, SystemMessage)]
    return system + others[-MAX_MESSAGES:]

def chat(history, user_text):
    if not history:
        history = [SystemMessage(content=SYSTEM_PROMPT)]
    history.append(HumanMessage(content=user_text))
    history = trim_history(history)
    reply = llm.invoke(history)
    history.append(AIMessage(content=reply.content))
    history = trim_history(history)
    return reply.content, history
