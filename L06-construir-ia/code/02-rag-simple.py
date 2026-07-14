"""Ejemplo 2: RAG simple con embeddings y búsqueda por similitud.

Requisitos: pip install numpy
"""
import numpy as np
from typing import List

# Simulación de embeddings (en producción usar OpenAI/Cohere/local)
def embedding_simulado(texto: str) -> np.ndarray:
    """Genera un embedding determinista basado en caracteres."""
    np.random.seed(sum(ord(c) for c in texto) % 10000)
    return np.random.randn(128).astype(np.float32)

def similitud_coseno(a: np.ndarray, b: np.ndarray) -> float:
    """Calcula similitud coseno entre dos vectores."""
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

class RAGSimple:
    """Sistema RAG mínimo: indexa documentos y busca los más relevantes."""

    def __init__(self):
        self.documentos: List[str] = []
        self.embeddings: List[np.ndarray] = []

    def indexar(self, documentos: List[str]):
        """Indexa una lista de documentos."""
        self.documentos = documentos
        self.embeddings = [embedding_simulado(d) for d in documentos]
        print(f"Indexados {len(documentos)} documentos")

    def buscar(self, consulta: str, top_k: int = 3) -> List[tuple]:
        """Busca los documentos más relevantes para la consulta."""
        emb_consulta = embedding_simulado(consulta)
        scores = [(i, similitud_coseno(emb_consulta, e)) for i, e in enumerate(self.embeddings)]
        scores.sort(key=lambda x: x[1], reverse=True)
        return [(self.documentos[i], score) for i, score in scores[:top_k]]

if __name__ == "__main__":
    rag = RAGSimple()
    docs = [
        "Python es un lenguaje de programación interpretado y de alto nivel.",
        "Los transformers son la arquitectura base de los LLMs modernos.",
        "RAG combina recuperación de documentos con generación de texto.",
        "FastAPI permite crear APIs REST de alto rendimiento en Python.",
        "Los embeddings representan texto como vectores numéricos.",
    ]
    rag.indexar(docs)

    consulta = "¿Cómo funcionan los modelos de lenguaje?"
    resultados = rag.buscar(consulta)
    print(f"\nConsulta: {consulta}")
    for doc, score in resultados:
        print(f"  [{score:.3f}] {doc}")
