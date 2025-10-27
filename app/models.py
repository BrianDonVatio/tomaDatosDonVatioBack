from sqlalchemy import Column, Integer, String, DateTime, func
from app.db import Base

class ColaboradorLead(Base):
    __tablename__ = "colaboradores_leads"

    id = Column(Integer, primary_key=True, index=True)
    # Campos clave del formulario
    razon_social = Column(String(200), nullable=False)
    cif = Column(String(50), nullable=False)
    admin_nombre = Column(String(200), nullable=False)
    admin_dni = Column(String(50), nullable=False)
    contacto_nombre = Column(String(200), nullable=False)
    contacto_tel = Column(String(50), nullable=False)
    contacto_email = Column(String(200), nullable=False)
    direccion = Column(String(300), nullable=False)
    cp = Column(String(20), nullable=False)
    poblacion = Column(String(200), nullable=False)
    iban = Column(String(50), nullable=False)
    irpf = Column(String(10), nullable=True)
    pref_facturacion = Column(String(20), nullable=False)   # 'autofactura' | 'envio'
    consent_tyc = Column(String(5), nullable=False)         # "true"/"false"
    consent_privacidad = Column(String(5), nullable=False)
    consent_marketing = Column(String(5), nullable=False)
    resp_nombre = Column(String(200), nullable=True)
    resp_cargo = Column(String(200), nullable=True)
    resp_tel = Column(String(50), nullable=True)
    resp_email = Column(String(200), nullable=True)

    created_at = Column(DateTime, server_default=func.now(), nullable=False)
