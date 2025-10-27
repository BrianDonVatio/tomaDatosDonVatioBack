import csv
from io import StringIO

from fastapi import BackgroundTasks, Depends, FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from app import crud, schemas
from app.crud import listar_contactos
from app.db import get_db, init_db
from app.schemas import ContactoListItem
from app.services.emailer import send_contact_email
from app.services.exporter import generate_contactos_csv

app = FastAPI(title="API Contacto")

# CORS dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Estáticos (si los usas)
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
app.mount("/storage", StaticFiles(directory="storage"), name="storage")

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/contacto", response_model=schemas.ContactoOut, status_code=201)
def crear_contacto(
    payload: schemas.ContactoIn,
    background: BackgroundTasks,
    db: Session = Depends(get_db),
):
    # 1) Guardar en BD
    contacto = crud.crear_contacto(db, payload)

    # 2) Enviar correo en background (para no bloquear la respuesta)
    background.add_task(send_contact_email, payload)

    return {"ok": True, "id": contacto.id}

@app.get("/contactos", response_model=schemas.PaginatedContactos)
def get_contactos(
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=200),
    q: str | None = Query(None),
    db: Session = Depends(get_db),
):
    offset = (page - 1) * per_page
    rows, total = listar_contactos(db, q, per_page, offset)
    items = [ContactoListItem(
        id=r.id, nombre=r.nombre, email=r.email, telefono=r.telefono,
        cif_empresa=r.cif_empresa, dni_usuario=r.dni_usuario, created_at=r.created_at
    ) for r in rows]
    return {"items": items, "total": total}

@app.get("/contactos/export", response_class=StreamingResponse)
def export_contactos_csv(db: Session = Depends(get_db)):
    output = generate_contactos_csv(db)
    return StreamingResponse(
        output,
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="contactos.csv"'}
    )