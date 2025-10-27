import smtplib
from email.message import EmailMessage
from app.config import SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, SMTP_FROM, SMTP_TO, SMTP_USE_TLS
from app.schemas import ColaboradorLeadIn
import logging

log = logging.getLogger("emailer")

def _send(subject: str, body: str):
    if not SMTP_HOST or not SMTP_TO:
        log.warning("SMTP no configurado; se omite envío.")
        return
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = SMTP_FROM
    msg["To"] = SMTP_TO
    msg.set_content(body)

    try:
        if SMTP_PORT == 465:
            with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=20) as s:
                if SMTP_USER: s.login(SMTP_USER, SMTP_PASS)
                s.send_message(msg)
        else:
            with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=20) as s:
                if SMTP_USE_TLS: s.starttls()
                if SMTP_USER: s.login(SMTP_USER, SMTP_PASS)
                s.send_message(msg)
        log.info("Correo enviado correctamente.")
    except Exception as e:
        log.error(f"Error enviando correo: {e}")

def send_nuevo_lead_email(d: ColaboradorLeadIn):
    body = (
        "Nuevo lead de colaborador:\n\n"
        f"Razón social: {d.razon_social}\n"
        f"CIF/DNI: {d.cif}\n"
        f"Administrador: {d.admin_nombre} ({d.admin_dni})\n"
        f"Contacto: {d.contacto_nombre} | {d.contacto_tel} | {d.contacto_email}\n"
        f"Dirección: {d.direccion}, {d.cp} {d.poblacion}\n"
        f"IBAN: {d.iban}\n"
        f"IRPF: {d.irpf}\n"
        f"Pref. facturación: {d.pref_facturacion}\n"
        f"Consentimientos: TYC={d.consent_tyc}, Priv={d.consent_privacidad}, Mkt={d.consent_marketing}\n"
        f"Responsable: {d.resp_nombre} | {d.resp_cargo} | {d.resp_tel} | {d.resp_email}\n"
    )
    _send("Nuevo lead (colaborador)", body)
