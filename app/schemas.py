from pydantic import BaseModel, EmailStr, Field, validator
from typing import Literal, Optional
from datetime import datetime

class ColaboradorLeadIn(BaseModel):
    razon_social: str
    cif: str
    admin_nombre: str
    admin_dni: str
    contacto_nombre: str
    contacto_tel: str = Field(..., min_length=6, max_length=20)
    contacto_email: EmailStr
    direccion: str
    cp: str
    poblacion: str
    iban: str
    irpf: Optional[float] = None
    pref_facturacion: Literal["autofactura", "envio"]
    consent_tyc: bool
    consent_privacidad: bool
    consent_marketing: bool
    resp_nombre: Optional[str] = ""
    resp_cargo: Optional[str] = ""
    resp_tel: Optional[str] = ""
    resp_email: Optional[EmailStr] = None

    # 👇 esta versión funciona en Pydantic v1.x
    @validator("resp_email", pre=True)
    def empty_to_none(cls, v):
        if isinstance(v, str) and not v.strip():
            return None
        return v


class ColaboradorLeadOut(BaseModel):
    ok: bool
    id: int


class ColaboradorLeadItem(BaseModel):
    id: int
    razon_social: str
    cif: str
    admin_nombre: str
    admin_dni: str
    contacto_nombre: str
    contacto_tel: str
    contacto_email: str
    direccion: str
    cp: str
    poblacion: str
    iban: str
    irpf: str | None
    pref_facturacion: str
    consent_tyc: str
    consent_privacidad: str
    consent_marketing: str
    resp_nombre: Optional[str] | None
    resp_cargo: str | None
    resp_tel: str | None
    resp_email: str | None
    created_at: datetime
