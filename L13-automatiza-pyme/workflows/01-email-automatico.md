# Automatización de email marketing
## Descripción
Workflow que segmenta contactos, programa campañas y hace seguimiento automático.
## Herramientas
n8n o Make.com + Brevo/Mailchimp
## Pasos
1. **Trigger**: Nuevo contacto en CRM o formulario web
2. **Segmentar**: Clasificar por sector, tamaño, interés
3. **Secuencia**: Enviar email bienvenida (día 0), contenido (día 3), oferta (día 7)
4. **Condicional**: Si abre email → enviar siguiente. Si no → recordatorio.
5. **CRM**: Actualizar estado del lead
## Nodos n8n
- Webhook → IF (segmento) → Brevo Send Email → Wait → IF (opened) → Brevo Send Email
## Coste estimado
0 EUR (n8n self-hosted + Brevo free tier hasta 300 emails/día)
