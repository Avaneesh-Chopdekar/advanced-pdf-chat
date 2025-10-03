from google import genai
from google.genai.types import ContentEmbedding
from llama_index.readers.file import PDFReader
from llama_index.core.node_parser import SentenceSplitter
from dotenv import load_dotenv
from llama_index.readers.file.paged_csv.base import Path

_ = load_dotenv()

# TODO: Replace Google Gemini with Ollama nomic-embed-text

client = genai.Client()
EMBED_MODEL = 'gemini-embedding-001'
EMBED_DIM = 3072

splitter = SentenceSplitter(chunk_size=1000, chunk_overlap=200)

def load_and_chunk_pdf(path: str):
    docs = PDFReader().load_data(file=Path(path))
    texts = [d.text for d in docs if getattr(d, 'text', None)]
    chunks = []
    for t in texts:
        chunks.extend(splitter.split_text(t))
    return chunks

def embed_texts(texts: list[str]) -> list[ContentEmbedding]:
    response = client.models.embed_content(
        model=EMBED_MODEL,
        contents=list(texts)
    )
    if not response.embeddings:
        return []
    return [embedding for embedding in response.embeddings]
