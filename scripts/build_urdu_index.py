import math
import re
import sqlite3
import sys
import unicodedata
from collections import Counter
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
URDU_DATA_DIR = PROJECT_ROOT / "backend" / "data" / "Urdu"
INDEX_DIR = PROJECT_ROOT / "backend" / "data" / "vector_store_ur"
DB_PATH = INDEX_DIR / "urdu_fts.sqlite3"


def read_pdf(path):
    try:
        import fitz

        doc = fitz.open(path)
        return "\n".join(page.get_text("text") for page in doc)
    except Exception:
        try:
            from pypdf import PdfReader

            reader = PdfReader(str(path))
            return "\n".join(page.extract_text() or "" for page in reader.pages)
        except Exception as exc:
            print(f"Could not read {path.name}: {type(exc).__name__}")
            return ""


def normalize(text):
    text = str(text or "")
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("\u200c", " ").replace("\u200f", " ").replace("\ufeff", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def chunks(text, size=900, overlap=140):
    text = normalize(text)
    if not text:
        return []
    parts = []
    start = 0
    while start < len(text):
        end = min(len(text), start + size)
        chunk = text[start:end].strip()
        if len(chunk) > 80:
            parts.append(chunk)
        if end == len(text):
            break
        start = max(end - overlap, start + 1)
    return parts


def tokens(text):
    return re.findall(r"[\w\u0600-\u06ff]+", str(text or "").lower())


def build_index():
    pdfs = sorted(URDU_DATA_DIR.glob("*.pdf"))
    if not pdfs:
        raise RuntimeError(f"No Urdu PDFs found in {URDU_DATA_DIR}")

    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()

    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT NOT NULL,
            chunk_index INTEGER NOT NULL,
            content TEXT NOT NULL,
            token_counts TEXT NOT NULL
        )
        """
    )
    conn.execute("CREATE VIRTUAL TABLE chunks_fts USING fts5(content, source)")

    total = 0
    for pdf in pdfs:
        text = read_pdf(pdf)
        for index, chunk in enumerate(chunks(text)):
            counts = Counter(tokens(chunk))
            conn.execute(
                "INSERT INTO chunks(source, chunk_index, content, token_counts) VALUES (?, ?, ?, ?)",
                (pdf.name, index, chunk, " ".join(f"{k}:{v}" for k, v in counts.items())),
            )
            conn.execute(
                "INSERT INTO chunks_fts(rowid, content, source) VALUES (last_insert_rowid(), ?, ?)",
                (chunk, pdf.name),
            )
            total += 1

    conn.commit()
    conn.close()
    print(f"Created Urdu index: {DB_PATH}")
    print(f"Indexed PDFs: {len(pdfs)}")
    print(f"Indexed chunks: {total}")


if __name__ == "__main__":
    sys.path.insert(0, str(PROJECT_ROOT))
    build_index()
