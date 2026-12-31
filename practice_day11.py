from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.embeddings import Embeddings
from fastembed import TextEmbedding
from langchain_chroma import Chroma

load_dotenv()

# mana own embeddings class (Day 10 dhi)
class MyEmbeddings(Embeddings):
    def __init__(self):
        self.model = TextEmbedding()
    def embed_documents(self, texts):
        return [[float(x) for x in v] for v in self.model.embed(texts)]
    def embed_query(self, text):
        return [float(x) for x in list(self.model.embed([text]))[0]]

# PDF load chey (source + page automatic ga vastayi)
docs = PyPDFLoader("data/ai_notes.pdf").load()
print("Pages:", len(docs))

# chunks chey
splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
chunks = splitter.split_documents(docs)
print("Chunks:", len(chunks))

# Chroma lo save chey
db = Chroma.from_documents(
    documents=chunks,
    embedding=MyEmbeddings(),
    persist_directory="./chroma_db3",
    ids=[str(i) for i in range(len(chunks))]
)
print("Saved in Chroma!")

retriever = db.as_retriever(search_kwargs={"k": 3})
llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0)

def ask(question):
    results = retriever.invoke(question)
    context = "\n\n".join([doc.page_content for doc in results])

    prompt = f"""Answer only from the context below.
If the answer is not in the context, say exactly: I don't know
Do not use outside knowledge.

Context:
{context}

Question: {question}
Answer in 2-3 simple lines."""

    reply = llm.invoke(prompt)
    print("\nQUESTION:", question)
    print("ANSWER:", reply.content)
    print("SOURCES:")
    seen = set()
    for doc in results:
        src = doc.metadata.get("source") + " | Page: " + str(doc.metadata.get("page", 0) + 1)
        if src not in seen:
            print("-", src)
            seen.add(src)
# notes lo unna 3 questions
ask("What is artificial intelligence?")
ask("What is deep learning?")
ask("Where is AI used?")
ask("What is machine learning?")
ask("What is NLP?")

# notes lo leni 2 questions
ask("What is the capital of France?")
ask("Who won the cricket world cup?")