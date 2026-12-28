import os
os.environ["USER_AGENT"] = "StudyBuddy/1.0"

from Studybuddy.loaders import load_pdf, load_text, load_web

print("=== PDF ===")
pdf_docs = load_pdf()
print("Pages:", len(pdf_docs))
print("Metadata:", pdf_docs[0].metadata)
print(pdf_docs[0].page_content[:300])

print("\n=== TEXT ===")
text_docs = load_text()
print("Documents:", len(text_docs))
print("Metadata:", text_docs[0].metadata)
print(text_docs[0].page_content[:300])

print("\n=== WEB ===")
web_docs = load_web("https://en.wikipedia.org/wiki/Artificial_intelligence")
print("Documents:", len(web_docs))
print("Metadata:", web_docs[0].metadata)
print("Characters:", len(web_docs[0].page_content))
print(web_docs[0].page_content[:300])
from Studybuddy.chains import summarise_stuff, summarise_map_reduce

print("\n=== STUFF: TEXT NOTES ===")
print(summarise_stuff(text_docs))

print("\n=== MAP-REDUCE: PDF ===")
print(summarise_map_reduce(pdf_docs))

print("\n=== STUFF: WEB PAGE ===")
small_web = load_web("https://en.wikipedia.org/wiki/Turing_test")
print("Characters:", len(small_web[0].page_content))
print(summarise_stuff(small_web))