import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """
    Configuración base del sistema de control de acceso
    Centro Universitario SABES - Comonfort
    """
    SECRET_KEY = os.getenv("SECRET_KEY", "sabes_comonfort_clave_temporal_desarrollo")

    # Ruta ABSOLUTA del proyecto
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))

    # Si existe DATABASE_URL en .env la usa; si no, fuerza SQLite con ruta ABSOLUTA
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        f"sqlite:///{os.path.join(BASE_DIR, 'acceso.db')}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = True
    TESTING = False
    SYSTEM_NAME = "Sistema de Control de Acceso - SABES Comonfort"
