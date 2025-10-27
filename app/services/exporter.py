import csv
from io import StringIO
from sqlalchemy.orm import Session
from app import models

def generate_contactos_csv(db: Session) -> StringIO:
    """
    Devuelve un buffer CSV con todos los contactos.
    """
    output = StringIO(newline="")  # evita líneas en blanco en Windows
    writer = csv.writer(output)
    writer.writerow(["id","nombre","email","telefono","cif_empresa","dni_usuario","created_at"])

    # Si prefieres SQLAlchemy 2.0 style: usar select(models.Contacto) + scalars()
    for c in db.query(models.Contacto).order_by(models.Contacto.created_at.desc()):
        writer.writerow([c.id, c.nombre, c.email, c.telefono, c.cif_empresa, c.dni_usuario, c.created_at])

    output.seek(0)
    return output
