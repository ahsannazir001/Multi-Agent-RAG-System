import sys
import os
import argparse

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.rag.vector_store import build_vector_store


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build Chroma vector database from PDFs.")
    parser.add_argument("--lang", choices=["en", "ur"], default="en", help="Build English or Urdu vector store.")
    args = parser.parse_args()

    print(f"Building {args.lang} vector database from PDFs...")
    build_vector_store(lang=args.lang)
    print(f"{args.lang} vector database created successfully!")
