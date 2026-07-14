# Lead scoring y CRM inteligente

## Contexto

Prompt para diseñar un sistema de lead scoring que priorice los leads con mayor probabilidad de conversión. Basado en el capítulo 7 del libro "Marketing con IA".

## Prompt completo

```
Actúa como revenue operations manager senior.

MI EMPRESA:
- Modelo: [B2B / B2C / SaaS / servicios]
- Ticket medio: [X EUR]
- Ciclo de venta: [N días/semanas]
- Fuentes de leads: [web, LinkedIn, referidos, eventos, etc.]
- CRM: [HubSpot / Salesforce / Pipedrive / otro]

DATOS DE CONVERSIÓN:
- Leads mensuales: [N]
- Tasa de conversión actual: [X%]
- Características de los mejores clientes: [describir]

INSTRUCCIONES:

1. MODELO DE SCORING (100 puntos máximo)

   DATOS DEMOGRÁFICOS (40 puntos max):
   | Criterio | Valor | Puntos |
   |----------|-------|--------|
   | Cargo: C-level/Director | Match exacto | +15 |
   | Cargo: Manager | Match parcial | +8 |
   | Cargo: Otro | No match | 0 |
   | Sector: [sector target] | Match | +10 |
   | Tamaño empresa: [rango ideal] | Match | +10 |
   | País: [mercado principal] | Match | +5 |

   COMPORTAMIENTO (40 puntos max):
   | Acción | Puntos |
   |--------|--------|
   | Visita página de precios | +10 |
   | Descarga lead magnet | +8 |
   | Asiste a webinar | +8 |
   | Abre 3+ emails | +5 |
   | Visita web 3+ veces en 7 días | +5 |
   | Rellena formulario de contacto | +15 |
   | Solicita demo | +20 |

   ENGAGEMENT NEGATIVO:
   | Acción | Puntos |
   |--------|--------|
   | No abre emails en 30 días | -10 |
   | Email rebotado | -15 |
   | Se da de baja newsletter | -20 |
   | Web: solo 1 visita, bounce | -5 |

2. UMBRALES DE ACCIÓN
   - 0-30 puntos: FRÍO. Nurturing automático.
   - 31-60 puntos: TIBIO. Enviar contenido de valor, monitorizar.
   - 61-80 puntos: CALIENTE. SDR contacta en < 24h.
   - 81-100 puntos: MUY CALIENTE. Llamada inmediata del comercial.

3. AUTOMATIZACIONES CRM
   Para cada umbral, define:
   - Acción automática (email, tarea, notificación)
   - Responsable (marketing / SDR / comercial)
   - SLA de respuesta (tiempo máximo)

4. REVISIÓN DEL MODELO
   - Frecuencia: trimestral
   - Comparar score vs conversión real
   - Ajustar pesos según datos
   - Eliminar criterios que no correlacionan
```

## Output esperado

- Tabla de scoring con puntos por criterio
- Umbrales de acción con responsables
- Automatizaciones configurables en el CRM
- Plan de revisión trimestral del modelo

## Variaciones

- **SaaS product-led:** Scoring basado en uso del producto: sign-up, features usadas, frecuencia, invitaciones a equipo.
- **Enterprise (largo ciclo):** Scoring multi-contacto por cuenta, con ponderación por rol del stakeholder.
- **E-commerce:** Scoring basado en comportamiento de compra: carritos abandonados, visitas a categoría, valor del carrito.
- **Predictivo con IA:** Usar Claude para analizar los 50 últimos clientes ganados y los 50 perdidos, e identificar los patrones que predicen conversión.
