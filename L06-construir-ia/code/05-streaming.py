"""Ejemplo 5: Streaming de respuestas del LLM.

Simula el efecto de streaming token a token.
En producción usar stream=True en la API.
"""
import time
import sys

def simular_streaming(texto: str, delay: float = 0.03):
    """Simula streaming token a token."""
    palabras = texto.split()
    for i, palabra in enumerate(palabras):
        sys.stdout.write(palabra)
        sys.stdout.write(" " if i < len(palabras) - 1 else "\n")
        sys.stdout.flush()
        time.sleep(delay)

def ejemplo_streaming_api():
    """Ejemplo de cómo sería con la API real de Anthropic."""
    codigo = '''
# Con Anthropic SDK (producción):
from anthropic import Anthropic
client = Anthropic()

with client.messages.stream(
    model="claude-sonnet-4-20250514",
    max_tokens=500,
    messages=[{"role": "user", "content": "Explica RAG"}]
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
'''
    print("Código para streaming real:")
    print(codigo)
    print("\nSimulación de streaming:")
    simular_streaming(
        "RAG (Retrieval-Augmented Generation) es una técnica que combina "
        "la búsqueda de documentos relevantes con la generación de texto "
        "por un LLM. Primero se buscan los documentos más relevantes para "
        "la consulta del usuario, y luego se pasan como contexto al modelo "
        "para que genere una respuesta fundamentada en esos documentos."
    )

if __name__ == "__main__":
    ejemplo_streaming_api()
