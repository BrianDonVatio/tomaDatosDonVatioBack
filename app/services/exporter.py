import csv
from io import StringIO
from sqlalchemy.orm import Session
from app import models

def generate_colaboradores_csv(db: Session) -> StringIO:
    """
    Genera un buffer CSV con todos los colaboradores registrados.
    """
    output = StringIO(newline="")
    writer = csv.writer(output)

    writer.writerow([
        "id","razon_social","cif","admin_nombre","admin_dni",
        "contacto_nombre","contacto_tel","contacto_email",
        "direccion","cp","poblacion","iban","irpf",
        "pref_facturacion","consent_tyc","consent_privacidad","consent_marketing",
        "resp_nombre","resp_cargo","resp_tel","resp_email","created_at"
    ])

    for c in db.query(models.ColaboradorLead).order_by(models.ColaboradorLead.created_at.desc()):
        writer.writerow([
            c.id, c.razon_social, c.cif, c.admin_nombre, c.admin_dni,
            c.contacto_nombre, c.contacto_tel, c.contacto_email,
            c.direccion, c.cp, c.poblacion, c.iban, c.irpf,
            c.pref_facturacion, c.consent_tyc, c.consent_privacidad, c.consent_marketing,
            c.resp_nombre, c.resp_cargo, c.resp_tel, c.resp_email, c.created_at
        ])

    output.seek(0)
    return output
