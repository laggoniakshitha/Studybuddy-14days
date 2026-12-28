import os
os.environ["USER_AGENT"] = "StudyBuddy/1.0"

from langchain_core.documents import Document
from Studybuddy.loaders import load_web
from Studybuddy.chains import summarise_stuff

web_docs = load_web("https://en.wikipedia.org/wiki/Turing_test")
print("Full page characters:", len(web_docs[0].page_content))

# Stuff works only for small text, so take a small part of the page
small_part = [Document(
    page_content=web_docs[0].page_content[2000:8000],
    metadata=web_docs[0].metadata,
)]
print("Characters sent to LLM:", len(small_part[0].page_content))

print("\n=== STUFF: WEB PAGE (small part) ===")
print(summarise_stuff(small_part))