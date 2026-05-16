import chromadb


class VectorDB:
    def __init__(self, persist_dir: str = "vector_store", collection_name: str = "onboarding_docs"):
        self.client = chromadb.PersistentClient(path=persist_dir)
        self.collection_name = collection_name
        self.collection = self.client.get_or_create_collection(name=collection_name)

    def reset_collection(self) -> None:
        try:
            self.client.delete_collection(name=self.collection_name)
        except ValueError:
            pass

        self.collection = self.client.get_or_create_collection(name=self.collection_name)

    def add_chunks(self, chunks: list[dict], embeddings: list[list[float]]) -> None:
        ids = []
        documents = []
        metadatas = []

        for chunk in chunks:
            ids.append(f"{chunk['metadata']['source']}-{chunk['metadata']['chunk_index']}")
            documents.append(chunk["text"])
            metadatas.append(chunk["metadata"])

        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas,
        )

    def search(self, query_embedding: list[float], top_k: int = 3) -> list[dict]:
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
        )

        matches = []

        for index in range(len(results["documents"][0])):
            matches.append(
                {
                    "text": results["documents"][0][index],
                    "metadata": results["metadatas"][0][index],
                    "distance": results["distances"][0][index],
                }
            )

        return matches
