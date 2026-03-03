import os

# Folder where your .txt and .md files live
DOCS_FOLDER = os.path.join(os.path.dirname(__file__), "docs")

# ChromaDB storage path
CHROMA_PATH = os.path.join(os.path.dirname(__file__), "chroma_db")

# Collection name inside ChromaDB
COLLECTION_NAME = "local_docs"

# Ollama models
EMBEDDING_MODEL = "nomic-embed-text"
LLM_MODEL = "llama3.2:3b"

# Chunking settings
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50