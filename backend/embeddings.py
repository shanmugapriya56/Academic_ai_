import requests


OLLAMA_URL = "http://localhost:11434/api/embeddings"
MODEL_NAME = "nomic-embed-text"


def get_embedding(text):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": text
        },
        timeout=120
    )

    response.raise_for_status()

    data = response.json()

    return data["embedding"]


# Testing the embedding model
if __name__ == "__main__":

    sample_text = "A diode allows electric current to flow in one direction."

    vector = get_embedding(sample_text)

    print("Text:", sample_text)
    print("Embedding generated successfully!")
    print("Vector length:", len(vector))
    print("First 10 numbers:", vector[:10])