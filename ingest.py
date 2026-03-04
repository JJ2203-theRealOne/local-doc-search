import os
import chromadb
import ollama
from config import DOCS_FOLDER, CHROMA_PATH, COLLECTION_NAME, EMBEDDING_MODEL, CHUNK_SIZE, CHUNK_OVERLAP

def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def ingest_docs():
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = client.get_or_create_collection(name=COLLECTION_NAME)

    files_indexed = 0
    files_skipped = 0

    for filename in os.listdir(DOCS_FOLDER):
        if filename.endswith(".txt") or filename.endswith(".md"):
            filepath = os.path.join(DOCS_FOLDER, filename)

            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    text = f.read()
            except Exception as e:
                print(f"Skipped {filename}: {e}")
                files_skipped += 1
                continue

            if not text.strip():
                print(f"Skipped {filename}: file is empty")
                files_skipped += 1
                continue

            chunks = chunk_text(text)
            for i, chunk in enumerate(chunks):
                response = ollama.embeddings(model=EMBEDDING_MODEL, prompt=chunk)
                embedding = response["embedding"]
                doc_id = f"{filename}_chunk_{i}"
                collection.upsert(
                    ids=[doc_id],
                    embeddings=[embedding],
                    documents=[chunk],
                    metadatas=[{"filename": filename, "filepath": filepath}]
                )
            print(f"Indexed: {filename} ({len(chunks)} chunks)")
            files_indexed += 1

    print(f"\nDone! {files_indexed} file(s) indexed, {files_skipped} skipped.")

if __name__ == "__main__":
    ingest_docs()