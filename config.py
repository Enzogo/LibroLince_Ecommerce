
import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "devkey")

    DB_USER = os.getenv("DB_USER", "librerolince")        # tu usuario/schema en Oracle
    DB_PASSWORD = os.getenv("DB_PASSWORD", "tu_password")
    DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
    DB_PORT = os.getenv("DB_PORT", "1521")
    # Puede usar SERVICE_NAME o SID. Muchos despliegues usan SERVICE_NAME (p.ej. ORCLPDB1).
    DB_SERVICE = os.getenv("DB_SERVICE", "ORCLPDB1")
    # Cadena para cx_Oracle con service name
    SQLALCHEMY_DATABASE_URI = (
        f"oracle+cx_oracle://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/?service_name={DB_SERVICE}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False