from pypdf import PdfReader
from chunker import chunk_text


def extract_text_from_pdf(pdf_path):

    reader = PdfReader(pdf_path)

    all_pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text:
            all_pages.append({
                "page": page_number,
                "text": text
            })

    return all_pages

if __name__ == "__main__":

    pdf_path = "documents/sample.pdf"

    pages = extract_text_from_pdf(pdf_path)

    for page in pages:

        print(f"\n--- PAGE {page['page']} ---")

        chunks = chunk_text(page["text"], chunk_size=500, overlap=50)

        for i, chunk in enumerate(chunks, start=1):

            print(f"\n--- CHUNK {i} ---")

            print(chunk)