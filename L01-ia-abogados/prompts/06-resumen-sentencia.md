# Resumen de sentencia con IA

## Contexto

Prompt para que la IA genere un resumen estructurado de una sentencia judicial, extrayendo los elementos clave para uso profesional (preparación de informes, formación interna, base de datos jurisprudencial). Basado en el capítulo 7 del libro "IA para abogados".

## Prompt completo

```
Actúa como documentalista jurídico senior.

Genera una ficha resumen estructurada de la siguiente sentencia.

FORMATO DE FICHA:

DATOS IDENTIFICATIVOS:
- Tribunal: [nombre completo del órgano judicial]
- Número de resolución: [STS, SAP, STSJ...]
- Fecha: [dd/mm/aaaa]
- Ponente: [nombre]
- Recurso: [tipo y número]
- Jurisdicción: [civil / penal / contencioso / social]

PARTES:
- Demandante/Recurrente: [descripción anonimizada]
- Demandado/Recurrido: [descripción anonimizada]

OBJETO DEL LITIGIO:
[Resumen en 2-3 líneas de qué se discute]

HECHOS PROBADOS RELEVANTES:
[Máximo 5 puntos, solo los hechos que sustentan el fallo]

CUESTIÓN JURÍDICA:
[La pregunta de derecho que resuelve la sentencia]

FUNDAMENTOS JURÍDICOS CLAVE:
[Extracto literal de los 2-3 fundamentos más relevantes,
con número de FJ y párrafo]

DOCTRINA ESTABLECIDA:
[Regla jurídica que establece o confirma, en 1-2 frases]

FALLO:
[Estima / Desestima / Estima parcialmente + consecuencias]

NORMATIVA APLICADA:
[Lista de artículos citados como fundamento de la decisión]

VOTOS PARTICULARES:
[Si existen, resumen breve]

RELEVANCIA PRÁCTICA:
[Para qué tipo de casos es útil esta sentencia]

TAGS:
[5-7 palabras clave para indexación]

[PEGAR SENTENCIA AQUÍ]
```

## Output esperado

Ficha estructurada de 1-2 páginas con todos los campos completados. Los fundamentos jurídicos incluyen citas literales entrecomilladas. La doctrina establecida se formula como regla jurídica aplicable.

## Variaciones

- **Resumen ejecutivo para cliente:** Versión no técnica (sin citas legales) que explique qué ha decidido el tribunal y qué consecuencias tiene para el caso del cliente.
- **Comparativa de sentencias:** Adjuntar 3-5 sentencias y pedir una tabla comparativa con: tribunal, fecha, cuestión, doctrina y si confirma/contradice la línea mayoritaria.
- **Nota de jurisprudencia:** Generar una nota de 500 palabras para publicación en blog jurídico o newsletter, con análisis crítico de la sentencia y sus implicaciones prácticas.
- **Base de datos interna:** Generar las fichas en formato JSON o CSV para importar a la base de datos jurisprudencial del despacho.
