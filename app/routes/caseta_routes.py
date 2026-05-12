from flask import Blueprint, render_template, request
from flask_login import login_required, current_user

from app.database import db
from app.models.alumno import Alumno
from app.models.registro_acceso import RegistroAcceso

caseta_bp = Blueprint("caseta", __name__, url_prefix="/caseta")

@caseta_bp.route("/", methods=["GET", "POST"])
@login_required
def vista_caseta():
    mensaje = None
    tipo_mensaje = None
    sonido = None
    ultimo_mov = None

    if request.method == "POST":
        matricula = (request.form.get("matricula", "").strip()).upper()

        if ":" in matricula:
            matricula = matricula.split(":")[-1]

        if not matricula or len(matricula) > 30:
            mensaje = "Código inválido"
            tipo_mensaje = "danger"
            sonido = "error"
        else:
            alumno = Alumno.query.filter_by(matricula=matricula).first()

            if not alumno:
                mensaje = "Alumno no encontrado"
                tipo_mensaje = "danger"
                sonido = "error"
            elif not alumno.esta_activo():
                mensaje = "Alumno dado de baja"
                tipo_mensaje = "danger"
                sonido = "error"
            else:
                ultimo = (
                    RegistroAcceso.query
                    .filter_by(alumno_id=alumno.id)
                    .order_by(RegistroAcceso.fecha_hora.desc())
                    .first()
                )

                if ultimo and ultimo.tipo == "entrada":
                    tipo = "salida"
                else:
                    tipo = "entrada"

                registro = RegistroAcceso(
                    alumno_id=alumno.id,
                    usuario_id=current_user.id,
                    tipo=tipo,
                    caseta="Principal"
                )

                db.session.add(registro)
                db.session.commit()

                mensaje = f"{tipo.upper()} registrada para {alumno.nombre}"
                tipo_mensaje = "success"
                sonido = tipo
                ultimo_mov = {
                    "tipo": tipo,
                    "hora": registro.fecha_hora
                }

    return render_template(
        "caseta/acceso.html",
        mensaje=mensaje,
        tipo_mensaje=tipo_mensaje,
        sonido=sonido,
        ultimo_mov=ultimo_mov
    )