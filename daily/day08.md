# Day 8 - Document Loaders and Summarisation

## What I built
StudyBuddy can now read my own notes. I added a Summarise my notes
button in the app that reads data/ai_notes.pdf and shows a summary.

## What I learned
- PyPDFLoader loads a PDF, one Document per page
- TextLoader loads a text file
- WebBaseLoader loads a web page
- Every Document has page_content and metadata (source, page number)
- Stuff: put all text in one prompt. Good for small text.
- Map-reduce: summarise each chunk, then summarise the summaries.
  Good for large documents.

## What I tested
- PDF: data/ai_notes.pdf, 1 page
- Text: data/notes.txt, machine learning notes
- Web: Wikipedia Artificial Intelligence page, 235,773 characters
- Stuff summary for text notes and a small part of a web page
- Map-reduce summary for the PDF

## Bug I fixed
The Turing test Wikipedia page was 91,859 characters. Sending all of
it with stuff crossed the Groq rate limit of 8000 tokens.
Fix: send only a small part for stuff, use map-reduce for big documents.

Also fixed: NameError because summarise_map_reduce was not imported in app.py.

## Files changed
- Studybuddy/loaders.py (new)
- Studybuddy/chains.py (summarise_chain, summarise_stuff, summarise_map_reduce)
- app.py (Summarise my notes button)
- data/notes.txt, data/ai_notes.pdf
- requirements.txt (pypdf, langchain-community, beautifulsoup4)
