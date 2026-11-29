
import requests

from retriever import retrieve_context

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:3b"


def generate_answer(question, source=None):

    # Retrieve chunks from the selected PDF
    chunks = retrieve_context(
        question,
        top_k=5,
        source=source
    )

    # If no relevant text is found
    if not chunks:
        return "I couldn't find relevant text in this PDF."

    # Combine retrieved chunks into context
    context = "\n\n".join(
        chunk["text"] for chunk in chunks
    )

    # Create prompt for Qwen
    prompt = f"""
You are Academic AI, a helpful academic study assistant.

Answer the student's question using the provided context.

Instructions:
- Use the provided context to answer.
- Explain in simple, student-friendly language.
- For summary requests, organize the answer into clear points.
- Do not invent information outside the context.
- If the answer is not present, clearly say so.

Context from PDF:
{context}

Student Question:
{question}

Answer:
"""

    # Send prompt to Ollama
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        },
        timeout=300
    )

    response.raise_for_status()

    return response.json()["response"]


if __name__ == "__main__":

    question = "What is the purpose of a Zener diode?"

    answer = generate_answer(question)

    print("\nQuestion:", question)
    print("\nAI Answer:\n")
    print(answer)
