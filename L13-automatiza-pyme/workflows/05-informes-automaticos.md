# Generación automática de informes
## Descripción
Recopila datos de múltiples fuentes y genera informe PDF semanal/mensual.
## Herramientas
n8n + Google Analytics/PostHog + Stripe + Google Docs + PDF
## Pasos
1. **Trigger**: Cron semanal (viernes 17:00)
2. **Recopilar**: Datos de analytics, ventas, soporte
3. **Procesar**: Calcular KPIs, comparar con semana anterior
4. **Generar**: Rellenar plantilla Google Docs con datos
5. **Exportar**: Convertir a PDF
6. **Distribuir**: Enviar por email al equipo directivo
## Nodos n8n
- Cron → HTTP (Analytics API) → HTTP (Stripe API) → Code (KPIs) → Google Docs Update → Export PDF → Email Send
