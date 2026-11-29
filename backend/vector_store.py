from pathlib import Path
import chromadb

from embeddings import get_embedding


# Project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Save database permanently on disk
DB_PATH = PROJECT_ROOT / "chroma_db"

# Create a persistent ChromaDB client
client = chromadb.PersistentClient(path=str(DB_PATH))

# Create or access our collection
collection = client.get_or_create_collection(name="academic_notes")


# Store chunks in ChromaDB
def store_chunks(chunks, metadatas):

    ids = []

    for metadata in metadatas:

        source = metadata["source"]
        page = metadata["page"]
        chunk_number = metadata["chunk"]

        chunk_id = f"{source}_page{page}_chunk{chunk_number}"

        ids.append(chunk_id)

    # Convert text chunks into vectors
    vectors = [get_embedding(chunk) for chunk in chunks]

    # Store everything in ChromaDB
    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=vectors,
        metadatas=metadatas
    )

    print(f"Stored {len(chunks)} chunks successfully!")


# Search for relevant chunks
def search_chunks(question, top_k=3, source=None):

    question_vector = get_embedding(question)

    if source:
        results = collection.query(
            query_embeddings=[question_vector],
            n_results=top_k,
            where={"source": source}
        )
    else:
        results = collection.query(
            query_embeddings=[question_vector],
            n_results=top_k
        )

    return results


# Testing ChromaDB
if __name__ == "__main__":

    sample_chunks = [
        "A diode allows electric current to flow in one direction.",
        "A Zener diode is used for voltage regulation.",
        "A transistor is used for amplification and switching."
    ]

    sample_metadata = [
        {"source": "test_notes.pdf", "page": 1, "chunk": 1},
        {"source": "test_notes.pdf", "page": 2, "chunk": 1},
        {"source": "test_notes.pdf", "page": 3, "chunk": 1}
    ]

    # Store sample chunks
    store_chunks(sample_chunks, sample_metadata)

    # Search for relevant information
    question = "What component is used for voltage regulation?"

    results = search_chunks(question, top_k=2)

    print("\nQuestion:", question)
    print("\nRelevant chunks:")

    for text in results["documents"][0]:
        print("-", text)