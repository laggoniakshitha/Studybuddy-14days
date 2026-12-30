from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.embeddings import Embeddings
from fastembed import TextEmbedding
from langchain_chroma import Chroma

# mana own embeddings class
class MyEmbeddings(Embeddings):
    def __init__(self):
        self.model = TextEmbedding()
    def embed_documents(self, texts):
        return [[float(x) for x in v] for v in self.model.embed(texts)]
    def embed_query(self, text):
        return [float(x) for x in list(self.model.embed([text]))[0]]

# notes load chey
with open("data/notes.txt", "r") as f:
    text = f.read()

# chunks chey
splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
chunks = splitter.create_documents([text])
print("Chunks:", len(chunks))

# Chroma lo save chey
db = Chroma.from_documents(
    documents=chunks,
    embedding=MyEmbeddings(),
    persist_directory="./chroma_db2",
    ids=[str(i) for i in range(len(chunks))]
)
print("Saved in Chroma!")
print("Total vectors:", db._collection.count())

# Step 3: questions
retriever = db.as_retriever(search_kwargs={"k": 2})

questions = [
    "What is machine learning?",
    "What is a neural network?",
    "What is deep learning?",
    "How does AI learn from data?",
    "What is supervised learning?",
]

for q in questions:
    print("\nQUESTION:", q)
    results = retriever.invoke(q)
    for i, doc in enumerate(results, 1):
        print(f"--- Result {i} ---")
        print(doc.page_content[:200])
    
# Step 4: k compare
print("\n\n===== k COMPARE =====")
q = "What is machine learning?"

for k in [2, 6]:
    r = db.as_retriever(search_kwargs={"k": k})
    results = r.invoke(q)
    print(f"\nk = {k} -> {len(results)} chunks vachayi")
    for doc in results:
        print("-", doc.page_content[:80].replace("\n", " "))
        
# Step 5: Normal vs MMR
print("\n\n===== NORMAL vs MMR =====")
q = "What is machine learning?"

print("\nNORMAL search:")
r1 = db.as_retriever(search_kwargs={"k": 3})
for doc in r1.invoke(q):
    print("-", doc.page_content[:80].replace("\n", " "))

print("\nMMR search:")
r2 = db.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 3, "fetch_k": 5, "lambda_mult": 0.5}
)
for doc in r2.invoke(q):
    print("-", doc.page_content[:80].replace("\n", " "))