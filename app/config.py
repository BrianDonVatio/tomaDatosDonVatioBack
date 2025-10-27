import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data/app.db")

SMTP_HOST = os.getenv("SMTP_HOST", "smtp.ionos.es")
SMTP_PORT = int(os.getenv("SMTP_PORT", "465"))   # 465 SSL por defecto en IONOS
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASS = os.getenv("SMTP_PASS", "")
SMTP_FROM = os.getenv("SMTP_FROM", SMTP_USER or "no-reply@example.com")
SMTP_TO   = os.getenv("SMTP_TO", SMTP_USER or "admin@example.com")
SMTP_USE_TLS = os.getenv("SMTP_USE_TLS", "false").lower() == "true"  # para 587
