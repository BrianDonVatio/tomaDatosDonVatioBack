import smtplib
from email.message import EmailMessage
from app.config import SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, SMTP_FROM, SMTP_TO, USE_TLS
from app.schemas import ContactoIn
import logging

log = logging.getLogger("emailer")

def send_contact_email(contacto: ContactoIn):
    """
    Envío SMTP con soporte automático para TLS (587) o SSL (465).
    """
    if not SMTP_HOST or not SMTP_TO:
        log.warning("SMTP no configurado, se omite envío")
        return

    subject = "Nuevo contacto recibido"
    body = (
        "Se ha recibido un nuevo contacto:\n\n"
        f"Nombre: {contacto.nombre}\n"
        f"Email: {contacto.email}\n"
        f"Teléfono: {contacto.telefono}\n"
        f"CIF Empresa: {contacto.cif_empresa}\n"
        f"DNI Usuario: {contacto.dni_usuario}\n"
    )

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = SMTP_FROM
    msg["To"] = SMTP_TO
    msg.set_content(body)

    try:
        log.info(f"Conectando a {SMTP_HOST}:{SMTP_PORT} ...")

        if SMTP_PORT == 465:
            # SSL directo
            with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=20) as server:
                if SMTP_USER:
                    server.login(SMTP_USER, SMTP_PASS)
                server.send_message(msg)
        else:
            # 587 u otro puerto: STARTTLS
            with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=20) as server:
                if USE_TLS:
                    server.starttls()
                if SMTP_USER:
                    server.login(SMTP_USER, SMTP_PASS)
                server.send_message(msg)

        log.info("Correo enviado correctamente.")
    except Exception as e:
        log.error(f"Error enviando correo: {e}")
