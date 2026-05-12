"""
Inicialización de la Base de Datos
Sistema de Control de Acceso - SABES Comonfort
Solución robusta para registro de modelos
"""

from sqlalchemy import inspect

from main import app
from app.database import db

# IMPORTAR MODELOS (OBLIGATORIO)
from app.models.user import User, ROL_ADMIN, ROL_CASETA
from app.models.alumno import Alumno
from app.models.registro_acceso import RegistroAcceso


def inicializar_base_datos():
    with app.app_context():
        print("============================================", flush=True)
        print("INICIALIZANDO BASE DE DATOS", flush=True)
        print("============================================", flush=True)
        print(f"📌 DB URI: {app.config['SQLALCHEMY_DATABASE_URI']}", flush=True)

        # ✅ FORZAR CREACIÓN DE TABLAS USANDO EL ENGINE
        print("📦 Creando tablas (metadata + engine)...", flush=True)
        db.metadata.create_all(bind=db.engine)

        # Verificar tablas creadas
        insp = inspect(db.engine)
        tablas = insp.get_table_names()
        print(f"📋 Tablas presentes: {tablas}", flush=True)

        # Crear usuarios base
        if not User.query.filter_by(username="admin").first():
            print("👤 Creando usuario admin", flush=True)
            u = User(username="admin", rol=ROL_ADMIN, activo=True)
            u.set_password("admin123")
            db.session.add(u)

        if not User.query.filter_by(username="caseta").first():
            print("👤 Creando usuario caseta", flush=True)
            u = User(username="caseta", rol=ROL_CASETA, activo=True)
            u.set_password("caseta123")
            db.session.add(u)

        db.session.commit()

        print("✅ Base de datos lista y usuarios creados", flush=True)
        print("============================================", flush=True)


if __name__ == "__main__":
    inicializar_base_datos()