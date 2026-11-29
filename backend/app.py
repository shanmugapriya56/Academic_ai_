
from pathlib import Path

from flask import Flask, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename

from rag import generate_answer
from ingest import ingest_pdf


# Project folders
PROJECT_ROOT = Path(__file__).resolve().parent.parent
FRONTEND_FOLDER = PROJECT_ROOT / "frontend"
DOCUMENTS_FOLDER = PROJECT_ROOT / "documents"

DOCUMENTS_FOLDER.mkdir(exist_ok=True)


# Flask app
app = Flask(
    __name__,
    static_folder=str(FRONTEND_FOLDER),
    static_url_path=""
)

# Maximum uploaded PDF size: 20 MB
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024


# Home page
@app.route("/")
def home():
    return send_from_directory(FRONTEND_FOLDER, "index.html")


# Upload PDF
@app.route("/upload", methods=["POST"])
def upload_pdf():

    if "file" not in request.files:
        return jsonify({"error": "No PDF file received"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are allowed"}), 400

    filename = secure_filename(file.filename)

    if not filename:
        return jsonify({"error": "Invalid filename"}), 400

    pdf_path = DOCUMENTS_FOLDER / filename

    try:
        # Save uploaded PDF to documents folder
        file.save(pdf_path)

        # Extract PDF text, chunk it, and store it in ChromaDB
        ingest_pdf(pdf_path)

        return jsonify({
            "message": "PDF uploaded and processed successfully!",
            "filename": filename
        }), 200

    except Exception as e:
        print("PDF upload error:", e)

        return jsonify({
            "error": str(e)
        }), 500



# Ask AI
@app.route("/ask", methods=["POST"])
def ask_question():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Invalid JSON request"}), 400

    # Get question from frontend
    question = data.get("question", "").strip()

    # Get uploaded PDF filename from frontend
    source = data.get("source")

    if not question:
        return jsonify({"error": "Question cannot be empty"}), 400

    try:
        # Send both question and PDF filename to RAG
        answer = generate_answer(question, source=source)

        return jsonify({
            "answer": answer
        }), 200

    except Exception as e:
        print("AI answer error:", e)

        return jsonify({
            "error": str(e)
        }), 500



# Handle oversized files
@app.errorhandler(413)
def file_too_large(error):
    return jsonify({
        "error": "PDF is too large. Maximum size is 20 MB."
    }), 413


if __name__ == "__main__":
    app.run(debug=True)

