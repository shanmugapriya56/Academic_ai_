from pathlib import Path

from pdf_processor import extract_text_from_pdf
from chunker import chunk_text
from vector_store import store_chunks


# Locate the project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Folder containing academic PDFs
DOCUMENTS_FOLDER = PROJECT_ROOT / "documents"


def ingest_pdf(pdf_path):

    print(f"\nProcessing: {pdf_path.name}")

    # 1. Extract text from the PDF
    pages = extract_text_from_pdf(pdf_path)

    all_chunks = []
    all_metadata = []

    # 2. Split each page into chunks
    for page in pages:

        chunks = chunk_text(
            page["text"],
            chunk_size=500,
            overlap=50
        )

        # 3. Prepare metadata for every chunk
        for chunk_number, chunk in enumerate(chunks, start=1):

            all_chunks.append(chunk)

            all_metadata.append({
                "source": pdf_path.name,
                "page": page["page"],
                "chunk": chunk_number
            })

    # 4. Store chunks and embeddings in ChromaDB
    if all_chunks:

        store_chunks(all_chunks, all_metadata)

        print(f"Finished processing: {pdf_path.name}")
        print(f"Total chunks: {len(all_chunks)}")

    else:

        print("No text was extracted from this PDF.")


def ingest_all_pdfs():

    pdf_files = list(DOCUMENTS_FOLDER.glob("*.pdf"))

    if not pdf_files:

        print("No PDF files found in the documents folder.")
        return

    print(f"Found {len(pdf_files)} PDF file(s).")

    for pdf_path in pdf_files:

        ingest_pdf(pdf_path)


if __name__ == "__main__":

    ingest_all_pdfs()