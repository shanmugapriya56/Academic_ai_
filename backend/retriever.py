
from vector_store import search_chunks


def retrieve_context(question, top_k=3, source=None):

    # Search ChromaDB for relevant chunks
    results = search_chunks(
        question,
        top_k=top_k,
        source=source
    )

    retrieved_chunks = []

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    # Convert results into a clean format
    for document, metadata in zip(documents, metadatas):

        retrieved_chunks.append({
            "text": document,
            "source": metadata["source"],
            "page": metadata["page"]
        })

    return retrieved_chunks


# Test retrieval
if __name__ == "__main__":

    question = "What is the purpose of a Zener diode?"

    chunks = retrieve_context(question)

    print("\nQuestion:", question)
    print("\nRetrieved context:")

    for chunk in chunks:
        print(f"\nSource: {chunk['source']} | Page: {chunk['page']}")
        print(chunk["text"])
