from datetime import datetime

from app.database import db


class Alumno(db.Model):
    """
    Modelo de Alumno
    Sistema de Control de Acceso - SABES Comonfort
    """
    __tablename__ = "alumnos"

    id = db.Column(db.Integer, primary_key=True)

    # Datos institucionales
    matricula = db.Column(db.String(20), unique=True, nullable=False, index=True)
    nombre = db.Column(db.String(120), nullable=False)
    carrera = db.Column(db.String(100), nullable=True)

    # Estado del alumno
    # activo: puede ingresar
    # baja: acceso denegado
    estado = db.Column(db.String(10), nullable=False, default="activo")

    # Fechas de auditoría
    creado_en = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    actualizado_en = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False
    )

    # ==== Métodos de utilidad ====

    def esta_activo(self) -> bool:
        """Devuelve True si el alumno puede ingresar."""
        return self.estado == "activo"

    def desactivar(self) -> None:
        """Marca al alumno como dado de baja."""
        self.estado = "baja"

    def activar(self) -> None:
        """Activa nuevamente al alumno."""
        self.estado = "activo"

    def __repr__(self) -> str:
        return f"<Alumno {self.matricula} {self.nombre} estado={self.estado}>"
