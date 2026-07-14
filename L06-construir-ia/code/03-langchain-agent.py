"""Ejemplo 3: Agente con herramientas (patrón tool-use).

Demuestra el patrón de agente que decide qué herramienta usar.
Sin dependencias externas (simula el LLM).
"""
import json
import math
from datetime import datetime

# Definición de herramientas disponibles
HERRAMIENTAS = {
    "calculadora": {
        "descripcion": "Calcula expresiones matemáticas",
        "parametros": ["expresion"],
        "funcion": lambda expr: str(eval(expr, {"__builtins__": {}}, {"math": math}))
    },
    "fecha_actual": {
        "descripcion": "Devuelve la fecha y hora actual",
        "parametros": [],
        "funcion": lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    },
    "longitud_texto": {
        "descripcion": "Cuenta caracteres y palabras de un texto",
        "parametros": ["texto"],
        "funcion": lambda texto: json.dumps({"caracteres": len(texto), "palabras": len(texto.split())})
    }
}

def agente_decidir(consulta: str) -> tuple:
    """Simula la decisión del LLM sobre qué herramienta usar."""
    consulta_lower = consulta.lower()
    if any(w in consulta_lower for w in ["calcula", "suma", "multiplica", "cuanto"]):
        return "calculadora", {"expresion": "".join(c for c in consulta if c.isdigit() or c in "+-*/.() ") or "2+2"}
    elif any(w in consulta_lower for w in ["fecha", "hora", "hoy"]):
        return "fecha_actual", {}
    elif any(w in consulta_lower for w in ["cuenta", "caracteres", "palabras", "longitud"]):
        return "longitud_texto", {"texto": consulta}
    return None, {}

def ejecutar_agente(consulta: str):
    """Ejecuta el ciclo del agente: pensar → herramienta → responder."""
    print(f"\n🤖 Consulta: {consulta}")
    herramienta, params = agente_decidir(consulta)

    if herramienta and herramienta in HERRAMIENTAS:
        tool = HERRAMIENTAS[herramienta]
        print(f"🔧 Herramienta: {herramienta}")
        resultado = tool["funcion"](**params) if params else tool["funcion"]()
        print(f"📋 Resultado: {resultado}")
    else:
        print("💬 Sin herramienta necesaria. Respuesta directa del LLM.")

if __name__ == "__main__":
    ejecutar_agente("¿Cuánto es 15 * 7 + 3?")
    ejecutar_agente("¿Qué fecha es hoy?")
    ejecutar_agente("Cuenta las palabras de esta frase de ejemplo")
    ejecutar_agente("¿Qué opinas del tiempo?")
