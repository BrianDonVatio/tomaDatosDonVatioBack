from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class ContactoListItem(BaseModel):
    id: int
    nombre: str
    email: str
    telefono: str
    cif_empresa: str
    dni_usuario: str
    created_at: datetime

class PaginatedContactos(BaseModel):
    items: list[ContactoListItem]
    total: int


class ContactoIn(BaseModel):
    nombre: str = Field(..., min_length=2)
    email: EmailStr
    telefono: str = Field(..., min_length=6, max_length=20)
    cif_empresa: str
    dni_usuario: str

class ContactoOut(BaseModel):
    ok: bool
    id: int
