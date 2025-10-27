from sqlalchemy import Column, Integer, String, DateTime, func
from app.db import Base

class Contacto(Base):
    __tablename__ = "contactos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(200), nullable=False)
    email = Column(String(200), nullable=False)
    telefono = Column(String(50), nullable=False)
    cif_empresa = Column(String(50), nullable=False)
    dni_usuario = Column(String(50), nullable=False)

    created_at = Column(DateTime, server_default=func.now(), nullable=False)
