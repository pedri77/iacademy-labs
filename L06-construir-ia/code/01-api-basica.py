"""Ejemplo 1: Llamada básica a la API de Claude/OpenAI.

Requisitos: pip install anthropic
"""
import os

def llamada_api_basica():
    """Ejemplo mínimo de llamada a un LLM vía API."""
    try:
        from anthropic import Anthropic
        client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY", "tu-key-aqui"))
        respuesta = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=500,
            messages=[{"role": "user", "content": "Explica qué es un LLM en 3 frases."}]
        )
        print("Respuesta:", respuesta.content[0].text)
    except ImportError:
        print("Instala el SDK: pip install anthropic")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    llamada_api_basica()
