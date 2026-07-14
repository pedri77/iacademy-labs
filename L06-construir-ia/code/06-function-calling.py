"""Ejemplo 6: Function calling / Tool use.

Implementa el patrón de tool_use donde el LLM decide
qué función ejecutar y con qué parámetros.
"""
import json

# Definición de herramientas en formato estándar
TOOLS_SCHEMA = [
    {
        "name": "buscar_producto",
        "description": "Busca un producto en el catálogo por nombre o categoría",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Término de búsqueda"},
                "categoria": {"type": "string", "enum": ["electrónica", "hogar", "ropa"]},
                "precio_max": {"type": "number", "description": "Precio máximo en EUR"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "calcular_envio",
        "description": "Calcula el coste de envío para un código postal",
        "parameters": {
            "type": "object",
            "properties": {
                "codigo_postal": {"type": "string"},
                "peso_kg": {"type": "number"}
            },
            "required": ["codigo_postal", "peso_kg"]
        }
    }
]

# Implementación real de las funciones
CATALOGO = [
    {"nombre": "Portátil Pro", "categoria": "electrónica", "precio": 899},
    {"nombre": "Auriculares BT", "categoria": "electrónica", "precio": 49},
    {"nombre": "Lámpara LED", "categoria": "hogar", "precio": 29},
]

def buscar_producto(query: str, categoria: str = None, precio_max: float = None) -> str:
    resultados = [p for p in CATALOGO if query.lower() in p["nombre"].lower()]
    if categoria:
        resultados = [p for p in resultados if p["categoria"] == categoria]
    if precio_max:
        resultados = [p for p in resultados if p["precio"] <= precio_max]
    return json.dumps(resultados, ensure_ascii=False)

def calcular_envio(codigo_postal: str, peso_kg: float) -> str:
    base = 3.99
    coste = base + (peso_kg * 1.5)
    if codigo_postal.startswith("07") or codigo_postal.startswith("35"):
        coste += 5.0  # Suplemento islas
    return json.dumps({"coste_envio": round(coste, 2), "moneda": "EUR", "dias": 3})

FUNCIONES = {"buscar_producto": buscar_producto, "calcular_envio": calcular_envio}

def ejecutar_tool_call(tool_name: str, params: dict) -> str:
    """Ejecuta una función por nombre con los parámetros dados."""
    if tool_name in FUNCIONES:
        return FUNCIONES[tool_name](**params)
    return json.dumps({"error": f"Función {tool_name} no encontrada"})

if __name__ == "__main__":
    print("=== Simulación de function calling ===\n")

    # Simular que el LLM decide llamar a buscar_producto
    print("Usuario: Busca portátiles baratos")
    print("LLM decide: buscar_producto(query='Portátil', precio_max=1000)")
    resultado = ejecutar_tool_call("buscar_producto", {"query": "Portátil", "precio_max": 1000})
    print(f"Resultado: {resultado}\n")

    # Simular calcular_envio
    print("Usuario: ¿Cuánto cuesta enviar 2kg a Tenerife?")
    print("LLM decide: calcular_envio(codigo_postal='38001', peso_kg=2.0)")
    resultado = ejecutar_tool_call("calcular_envio", {"codigo_postal": "38001", "peso_kg": 2.0})
    print(f"Resultado: {resultado}")
