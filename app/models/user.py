from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

from app.database import db

# Constantes de roles (evita strings mágicos en el código)
ROL_CASETA = "caseta"
ROL_ADMIN = "admin"
ROL_CONSULTA = "consulta"

ROLES_PERMITIDOS = {ROL_CASETA, ROL_ADMIN, ROL_CONSULTA}


class User(UserMixin, db.Model):
    """
    Modelo de Usuario del sistema
    Sistema de Control de Acceso - SABES Comonfort
    """
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(60), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    rol = db.Column(db.String(20), nullable=False, default=ROL_CASETA)
    activo = db.Column(db.Boolean, default=True, nullable=False)

    creado_en = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    actualizado_en = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False
    )

    # ==== Métodos de seguridad ====

    def set_password(self, password: str) -> None:
        """
        Genera y guarda el hash seguro de la contraseña.
        Nunca almacena contraseñas en texto plano.
        """
        if not password or len(password) < 6:
            # Recomendación mínima institucional
            raise ValueError("La contraseña debe tener al menos 6 caracteres.")
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        """Valida una contraseña contra el hash almacenado."""
        return check_password_hash(self.password_hash, password)

    # ==== Métodos Flask-Login (UserMixin ya implementa la mayoría) ====

    def get_id(self) -> str:
        """Devuelve el ID como string (requerido por Flask-Login)."""
        return str(self.id)

    @property
    def is_active(self) -> bool:
        """
        Controla si el usuario puede iniciar sesión.
        Flask-Login consulta esta propiedad.
        """
        return bool(self.activo)

    # ==== Utilidades de rol ====

    def tiene_rol(self, *roles_requeridos: str) -> bool:
        """
        Verifica si el usuario cuenta con alguno de los roles requeridos.
        Uso: user.tiene_rol(ROL_ADMIN)  o  user.tiene_rol(ROL_ADMIN, ROL_CONSULTA)
        """
        return self.rol in roles_requeridos

    def set_rol(self, rol: str) -> None:
        """Asigna un rol válido; lanza error si no está permitido."""
        if rol not in ROLES_PERMITIDOS:
            raise ValueError(f"Rol no permitido: {rol}")
        self.rol = rol

    # ==== Representación ====

    def __repr__(self) -> str:
        return f"<User {self.id} {self.username} rol={self.rol} activo={self.activo}>"
    