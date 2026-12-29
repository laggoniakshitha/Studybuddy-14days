from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader

def load_pdf(path="data/ai_notes.pdf"):
    """Load a PDF and return a list of Documents, one per page."""
    loader = PyPDFLoader(path)
    return loader.load()

def load_text(path="data/notes.txt"):
    """Load a text file and return a list with one Document."""
    loader = TextLoader(path, encoding="utf-8")
    return loader.load()

def load_web(url):
    """Load a web page and return a list of Documents."""
    loader = WebBaseLoader(url)
    return loader.load()
def load_all():
    return load_pdf() + load_text()