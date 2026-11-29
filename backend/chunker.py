def chunk_text(text, chunk_size=500, overlap=50):

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# Testing the chunker
if __name__ == "__main__":

    sample_text = """
    A diode is a semiconductor device that allows current to flow in one direction.
    It is widely used in rectifier circuits.
    A Zener diode is used for voltage regulation.
    Transistors are semiconductor devices used for amplification and switching.
    """

    chunks = chunk_text(sample_text, chunk_size=15, overlap=3)

    for i, chunk in enumerate(chunks, start=1):

        print(f"\n--- CHUNK {i} ---")

        print(chunk)