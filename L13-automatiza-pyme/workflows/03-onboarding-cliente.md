# Onboarding automático de clientes
## Descripción
Proceso automatizado desde la firma del contrato hasta la primera reunión.
## Herramientas
n8n + Stripe + Brevo + Calendly + Google Drive
## Pasos
1. **Trigger**: Pago confirmado en Stripe
2. **Crear carpeta**: Google Drive con plantillas del proyecto
3. **Email bienvenida**: Con enlace Calendly para primera reunión
4. **CRM**: Crear registro de cliente con datos de Stripe
5. **Accesos**: Generar credenciales de portal/plataforma
6. **Seguimiento**: Si no agenda reunión en 48h → recordatorio
## Nodos n8n
- Stripe Webhook → Google Drive Create → Brevo Send → Supabase Insert → Wait 48h → IF (no meeting) → Brevo Reminder
