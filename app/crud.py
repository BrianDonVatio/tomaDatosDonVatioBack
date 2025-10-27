from sqlalchemy.orm import Session
from sqlalchemy import select
from app import models, schemas

def crear_lead(db: Session, data: schemas.ColaboradorLeadIn) -> models.ColaboradorLead:
    m = models.ColaboradorLead(
        razon_social=data.razon_social, cif=data.cif,
        admin_nombre=data.admin_nombre, admin_dni=data.admin_dni,
        contacto_nombre=data.contacto_nombre, contacto_tel=data.contacto_tel,
        contacto_email=str(data.contacto_email),
        direccion=data.direccion, cp=data.cp, poblacion=data.poblacion,
        iban=data.iban, irpf=str(data.irpf) if data.irpf is not None else "",
        pref_facturacion=data.pref_facturacion,
        consent_tyc=str(bool(data.consent_tyc)).lower(),
        consent_privacidad=str(bool(data.consent_privacidad)).lower(),
        consent_marketing=str(bool(data.consent_marketing)).lower(),
        resp_nombre=data.resp_nombre or "", resp_cargo=data.resp_cargo or "",
        resp_tel=data.resp_tel or "", resp_email=(str(data.resp_email) if data.resp_email else "")
    )
    db.add(m)
    db.commit()
    db.refresh(m)
    return m

def listar_leads(db: Session) -> list[models.ColaboradorLead]:
    return db.execute(
        select(models.ColaboradorLead).order_by(models.ColaboradorLead.created_at.desc())
    ).scalars().all()
