from pypdf import PdfReader

pdf_path = "documents/student_notes_session01.pdf"

reader = PdfReader(pdf_path)

print("Total pages:", len(reader.pages))

for i, page in enumerate(reader.pages, start=1):
    text = page.extract_text()

    print(f"\n--- PAGE {i} ---")
    print(text)