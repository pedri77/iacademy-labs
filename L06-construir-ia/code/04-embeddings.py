"""Ejemplo 4: Embeddings y búsqueda semántica.

Implementación educativa sin dependencias externas.
"""
import hashlib
import struct
from typing import List

def embedding_hash(texto: str, dim: int = 64) -> List[float]:
    """Genera un pseudo-embedding determinista usando SHA-256.

    En producción usar: OpenAI text-embedding-3-small,
    Cohere embed-v3, o sentence-transformers local.
    """
    h = hashlib.sha256(texto.lower().encode()).digest()
    # Expandir hash a la dimensión deseada
    vector = []
    for i in range(dim):
        seed = hashlib.sha256(h + struct.pack("I", i)).digest()[:4]
        val = struct.unpack("f", seed)[0]
        vector.append(val)
    # Normalizar
    norma = sum(v**2 for v in vector) ** 0.5
    return [v / norma for v in vector] if norma > 0 else vector

def similitud(a: List[float], b: List[float]) -> float:
    """Producto punto (vectores ya normalizados = similitud coseno)."""
    return sum(x * y for x, y in zip(a, b))

def busqueda_semantica(query: str, corpus: List[str], top_k: int = 3):
    """Busca los textos más similares semánticamente."""
    emb_query = embedding_hash(query)
    scores = [(texto, similitud(emb_query, embedding_hash(texto))) for texto in corpus]
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:top_k]

if __name__ == "__main__":
    corpus = [
        "La inteligencia artificial transforma la industria manufacturera",
        "Python es el lenguaje más popular para machine learning",
        "Los coches eléctricos reducen emisiones de CO2",
        "NIS2 obliga a las empresas europeas a mejorar su ciberseguridad",
        "Los embeddings permiten buscar por significado, no por palabras clave",
        "El fútbol es el deporte más popular del mundo",
    ]

    queries = ["IA en fábricas", "seguridad informática europea", "vehículos sostenibles"]
    for q in queries:
        print(f"\n🔍 '{q}':")
        for texto, score in busqueda_semantica(q, corpus):
            print(f"  [{score:+.4f}] {texto}")
