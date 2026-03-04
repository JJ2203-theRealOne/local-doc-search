# Local Doc Search

A local RAG-powered search engine for .txt and .md files using Ollama, ChromaDB and Streamlit. Runs entirely on your machine - no cloud, no API keys, no cost.

## Stack
- LLM: llama3.2:3b via Ollama
- Embeddings: nomic-embed-text via Ollama
- Vector DB: ChromaDB
- UI: Streamlit

## Setup

1. Install Ollama from ollama.com
2. Pull models:
ollama pull llama3.2:3b
ollama pull nomic-embed-text
3. Install dependencies:
pip install -r requirements.txt
4. Add your .txt or .md files to the docs/ folder
5. Run ingestion:
python ingest.py

## Screenshot
![Indexing terminal output](screenshot.png)

## Query UI Screenshot
![Streamlit UI](screenshot_ui.png)

## Known Limitations
- Semantic search only - keyword search planned for v2
- Not yet optimised for very large (1TB+) document collections
- Hybrid keyword + RAG architecture planned for v2