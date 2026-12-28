from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from .llm import get_llm
from .schemas import FlashcardSet, QuizSet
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


flashcard_prompt = ChatPromptTemplate.from_messages([
    ("system", "You make flashcards for students. Make exactly 5 flashcards."),
    ("human", "Make flashcards for topic: {topic}"),
])

quiz_prompt = ChatPromptTemplate.from_messages([
    ("system", "You make quizzes for students. Make exactly 3 questions. Each question must have exactly 4 options. correct_index is 0, 1, 2, or 3."),
    ("human", "Make a quiz for topic: {topic}"),
])

def make_flashcards(topic: str) -> FlashcardSet:
    structured_llm = llm.with_structured_output(FlashcardSet)
    chain = flashcard_prompt | structured_llm
    return chain.invoke({"topic": topic})

def make_quiz(topic: str) -> QuizSet:
    structured_llm = llm.with_structured_output(QuizSet)
    chain = quiz_prompt | structured_llm
    return chain.invoke({"topic": topic})

summarise_prompt = ChatPromptTemplate.from_messages([
    ("system", "You summarise study notes for students in simple English."),
    ("human", "Summarise this in 5 bullet points:\n\n{text}"),
])

summarise_chain = summarise_prompt | llm | parser

def summarise_stuff(docs):
    """Stuff: put all documents into one prompt. Good for small text."""
    text = "\n\n".join(doc.page_content for doc in docs)
    return summarise_chain.invoke({"text": text})

def summarise_map_reduce(docs, chunk_size=2000):
    """Map-reduce: summarise each chunk, then summarise the summaries."""
    text = "\n\n".join(doc.page_content for doc in docs)
    chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
    print(f"Map step: {len(chunks)} chunks")

    summaries = []
    for i, chunk in enumerate(chunks, start=1):
        print(f"Summarising chunk {i}/{len(chunks)}")
        summaries.append(summarise_chain.invoke({"text": chunk}))

    print("Reduce step: combining summaries")
    return summarise_chain.invoke({"text": "\n\n".join(summaries)})

