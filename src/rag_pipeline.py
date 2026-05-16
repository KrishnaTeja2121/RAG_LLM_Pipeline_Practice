import ollama

from embedder import Embedder
from vector_db import VectorDB


class RAGPipeline:
    def __init__(self, model_name: str = "llama3.2:3b"):
        self.embedder = Embedder()
        self.db = VectorDB()
        self.model_name = model_name

    def retrieve(self, question: str, top_k: int = 3) -> list[dict]:
        question_embedding = self.embedder.embed_texts([question])[0]
        results = self.db.search(question_embedding, top_k=top_k)
        return results

    def build_prompt(self, question: str, contexts: list[dict]) -> str:
        context_text = ""

        for index, item in enumerate(contexts, start=1):
            source = item["metadata"]["source"]
            chunk = item["metadata"]["chunk_index"]
            text = item["text"]

            context_text += f"[Source {index}: {source}, chunk {chunk}]\n{text}\n\n"

        return f"""
You are an employee onboarding assistant.

Answer the user's question using only the context below.
If the answer is not in the context, say: "I don't know based on the provided documents."

Context:
{context_text}

Question:
{question}

Answer:
"""

    def answer(self, question: str, top_k: int = 3) -> dict:
        contexts = self.retrieve(question, top_k=top_k)
        prompt = self.build_prompt(question, contexts)

        response = ollama.chat(
            model=self.model_name,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        return {
            "answer": response["message"]["content"],
            "sources": contexts,
        }
