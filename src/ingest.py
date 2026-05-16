from document_loader import load_documents
from chunker import chunk_documents
from embedder import Embedder
from vector_db import VectorDB


def main():
    documents = load_documents("data")
    chunks = chunk_documents(documents)

    embedder = Embedder()
    texts = [chunk["text"] for chunk in chunks]
    embeddings = embedder.embed_texts(texts)

    db = VectorDB()
    db.reset_collection()
    db.add_chunks(chunks, embeddings)

    print(f"Ingested {len(chunks)} chunk(s).")


if __name__ == "__main__":
    main()
