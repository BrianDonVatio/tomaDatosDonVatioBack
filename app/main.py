from app.services.exporter import generate_colaboradores_csv
from fastapi import FastAPI, Depends, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.db import get_db, init_db
from app import schemas, crud
from app.services.emailer import send_nuevo_lead_email

app = FastAPI(title="API Colaboradores")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ajusta en prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.on_event("startup")
def _startup():
    init_db()

@app.get("/health")
def health():
    return {"status": "ok"}

# POST /colaborador : crea lead + email
@app.post("/colaborador", response_model=schemas.ColaboradorLeadOut, status_code=201)
def crear_colaborador(
    payload: schemas.ColaboradorLeadIn,
    bg: BackgroundTasks,
    db: Session = Depends(get_db),
):
    lead = crud.crear_lead(db, payload)
    bg.add_task(send_nuevo_lead_email, payload)
    return {"ok": True, "id": lead.id}

# GET /colaboradores : todos
@app.get("/colaboradores", response_model=list[schemas.ColaboradorLeadItem])
def listar_colaboradores(db: Session = Depends(get_db)):
    rows = crud.listar_leads(db)
    return [schemas.ColaboradorLeadItem(
        id=r.id, razon_social=r.razon_social, cif=r.cif,
        admin_nombre=r.admin_nombre, admin_dni=r.admin_dni,
        contacto_nombre=r.contacto_nombre, contacto_tel=r.contacto_tel, contacto_email=r.contacto_email,
        direccion=r.direccion, cp=r.cp, poblacion=r.poblacion,
        iban=r.iban, irpf=r.irpf, pref_facturacion=r.pref_facturacion,
        consent_tyc=r.consent_tyc, consent_privacidad=r.consent_privacidad, consent_marketing=r.consent_marketing,
        resp_nombre=r.resp_nombre, resp_cargo=r.resp_cargo, resp_tel=r.resp_tel, resp_email=r.resp_email,
        created_at=r.created_at
    ) for r in rows]

@app.get("/colaboradores/export", response_class=StreamingResponse)
def export_colaboradores_csv(db: Session = Depends(get_db)):
    output = generate_colaboradores_csv(db)
    return StreamingResponse(
        output,
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="colaboradores.csv"'}
    )