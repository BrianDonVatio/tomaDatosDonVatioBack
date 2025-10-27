import os

# Base de datos (SQLite por defecto)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data/app.db")

# Email (SMTP)
SMTP_HOST = os.getenv("SMTP_HOST", "")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))   # 587 TLS típico
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASS = os.getenv("SMTP_PASS", "")
SMTP_FROM = os.getenv("SMTP_FROM", SMTP_USER or "no-reply@example.com")
SMTP_TO   = os.getenv("SMTP_TO", SMTP_USER or "admin@example.com")
USE_TLS   = os.getenv("SMTP_USE_TLS", "true").lower() == "true"
