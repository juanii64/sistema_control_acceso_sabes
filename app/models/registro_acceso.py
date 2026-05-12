from datetime import datetime

from app.database import db


class RegistroAcceso(db.Model):
    """
    Modelo de Registro de Accesos
    Sistema de Control de Acceso - SABES Comonfort
    """
    __tablename__ = "registros_acceso"

    id = db.Column(db.Integer, primary_key=True)

    # Relaciones
    alumno_id = db.Column(
        db.Integer,
        db.ForeignKey("alumnos.id"),
        nullable=False
    )

    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey("usuarios.id"),
        nullable=False
    )

    # Tipo de registro: entrada o salida
    tipo = db.Column(db.String(10), nullable=False)

    # Caseta donde se registró el acceso
    caseta = db.Column(db.String(100), nullable=False)

    # Fecha y hora del registro
    fecha_hora = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    # Relación ORM
    alumno = db.relationship(
        "Alumno",
        backref=db.backref("registros_acceso", lazy=True)
    )

    usuario = db.relationship(
        "User",
        backref=db.backref("registros_registrados", lazy=True)
    )

    # ==== Métodos de utilidad ====

    def es_entrada(self) -> bool:
        """Devuelve True si el registro es una entrada."""
        return self.tipo == "entrada"

    def es_salida(self) -> bool:
        """Devuelve True si el registro es una salida."""
        return self.tipo == "salida"

    def __repr__(self) -> str:
        return (
            f"<RegistroAcceso alumno_id={self.alumno_id} "
            f"tipo={self.tipo} caseta={self.caseta} "
            f"fecha={self.fecha_hora}>"
        )