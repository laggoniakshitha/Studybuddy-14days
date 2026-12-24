from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from llm import get_llm

llm = get_llm()
parser = StrOutputParser()

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a patient teacher. Explain clearly with one simple example."),
    ("human", "Explain {topic} for a {level} level student in 5-6 lines."),
])

explain_chain = explain_prompt | llm | parser

revision_prompt = ChatPromptTemplate.from_messages([
    ("system", "You make short revision notes for students."),
    ("human", "Turn this explanation into exactly 3 revision points:\n\n{explanation}"),
])

study_chain = (
    {"explanation": explain_chain}
    | revision_prompt
    | llm
    | parser
)
