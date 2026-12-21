
from pypdf import PdfReader


def extract_pdf(file):
    reader = PdfReader(file)
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            pages.append({
                "text": text,
                "page": page_number
            })

    return pages


def extract_txt(file):
    text = file.getvalue().decode(
        "utf-8",
        errors="replace"
    )

    return [{
        "text": text,
        "page": 1
    }]


def split_text(text, chunk_size=900, overlap=150):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def process_document(file):
    filename = file.name.lower()

    if filename.endswith(".pdf"):
        pages = extract_pdf(file)

    elif filename.endswith(".txt"):
        pages = extract_txt(file)

    else:
        raise ValueError("Only PDF and TXT files are supported.")

    all_chunks = []

    for page_data in pages:
        chunks = split_text(page_data["text"])

        for chunk in chunks:
            all_chunks.append({
                "text": chunk,
                "page": page_data["page"]
            })

    return all_chunks
