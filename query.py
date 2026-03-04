import chromadb
import ollama
import sys
from config import CHROMA_PATH, COLLECTION_NAME, EMBEDDING_MODEL, LLM_MODEL

def query_docs(question, n_results=10):
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = client.get_or_create_collection(name=COLLECTION_NAME)

    if collection.count() == 0:
        return "No documents indexed yet. Please run ingest.py first.", []

    count = collection.count()
    n_results = min(n_results, count)

    response = ollama.embeddings(model=EMBEDDING_MODEL, prompt=question)
    query_embedding = response["embedding"]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    chunks = results["documents"][0]
    metadatas = results["metadatas"][0]
    all_filenames = list(set([m["filename"] for m in metadatas]))

    context = "\n\n".join([
        f"[File: {metadatas[i]['filename']}]\n{chunks[i]}"
        for i in range(len(chunks))
    ])

    llm_response = ollama.chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "system",
                "content": f"""You are a local file search assistant.
You will be given context from multiple local files, each labeled with [File: filename].
You ONLY answer using the context provided, NEVER your own knowledge.
At the end of your answer you MUST add a line that says:
RELEVANT FILES: file1.txt, file2.txt
Only list files that directly answer the question.
If no files are relevant, respond with exactly:
'I could not find this in your local files.'
RELEVANT FILES: none"""
            },
            {
                "role": "user",
                "content": f"""Context from local files:
{context}

Question: {question}"""
            }
        ]
    )

    full_answer = llm_response["message"]["content"]

    # Parse relevant files from LLM response
    sources = []
    for line in full_answer.split("\n"):
        if line.startswith("RELEVANT FILES:"):
            files = line.replace("RELEVANT FILES:", "").strip()
            if files.lower() != "none":
                sources = [f.strip() for f in files.split(",")]
            break

    # Clean answer by removing the RELEVANT FILES line
    answer = "\n".join([
        line for line in full_answer.split("\n")
        if not line.startswith("RELEVANT FILES:")
    ]).strip()

    return answer, sources

if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else input("Ask a question: ")
    answer, sources = query_docs(question)
    print(f"\nAnswer: {answer}")
    print(f"\nSources: {sources}")