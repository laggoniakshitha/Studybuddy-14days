from langchain_text_splitters import RecursiveCharacterTextSplitter
from Studybuddy.loaders import load_all

docs = load_all()
print("Total documents:", len(docs))

for size, overlap in [(300, 50), (1000, 200), (2000, 200)]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=overlap,
    )
    chunks = splitter.split_documents(docs)

    avg_len = sum(len(c.page_content) for c in chunks) / len(chunks)

    print("\n--- chunk_size =", size, "overlap =", overlap, "---")
    print("Number of chunks:", len(chunks))
    print("Average length:", round(avg_len))
    print("First chunk ending:", repr(chunks[0].page_content[-80:]))