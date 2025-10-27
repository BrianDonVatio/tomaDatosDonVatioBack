from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app import models, schemas

def crear_contacto(db: Session, data: schemas.ContactoIn) -> models.Contacto:
    contacto = models.Contacto(
        nombre=data.nombre,
        email=data.email,
        telefono=data.telefono,
        cif_empresa=data.cif_empresa,
        dni_usuario=data.dni_usuario,
    )
    db.add(contacto)
    db.commit()
    db.refresh(contacto)
    return contacto


def listar_contactos(db: Session, q: str | None, limit: int, offset: int):
    filtros = []
    if q:
        like = f"%{q}%"
        filtros.append(or_(
            models.Contacto.nombre.ilike(like),
            models.Contacto.email.ilike(like),
            models.Contacto.telefono.ilike(like),
            models.Contacto.cif_empresa.ilike(like),
            models.Contacto.dni_usuario.ilike(like),
        ))

    base = select(models.Contacto).where(*filtros).order_by(models.Contacto.created_at.desc())
    total_q = select(func.count()).select_from(models.Contacto).where(*filtros)

    total = db.execute(total_q).scalar_one()
    rows = db.execute(base.limit(limit).offset(offset)).scalars().all()
    return rows, total