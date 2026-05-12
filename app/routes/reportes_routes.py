from datetime import datetime, date
import csv
import io

from flask import Blueprint, render_template, request, send_file
from flask_login import login_required

from app.models.registro_acceso import RegistroAcceso

reportes_bp = Blueprint("reportes", __name__, url_prefix="/reportes")


@reportes_bp.route("/", methods=["GET"])
@login_required
def index():
    # Leer fecha del querystring (YYYY-MM-DD); si no viene, usar hoy.
    fecha_str = request.args.get("fecha")
    try:
        d = datetime.strptime(fecha_str, "%Y-%m-%d").date() if fecha_str else date.today()
    except ValueError:
        d = date.today()

    start = datetime.combine(d, datetime.min.time())
    end = datetime.combine(d, datetime.max.time())

    # Consulta de registros dentro del día seleccionado
    registros = (
        RegistroAcceso.query
        .filter(RegistroAcceso.fecha_hora >= start, RegistroAcceso.fecha_hora <= end)
        .order_by(RegistroAcceso.fecha_hora.desc())
        .all()
    )

    return render_template("reportes/diario.html", registros=registros, fecha=d)


@reportes_bp.route("/csv", methods=["GET"])
@login_required
def export_csv():
    # Mismo filtro de fecha
    fecha_str = request.args.get("fecha")
    try:
        d = datetime.strptime(fecha_str, "%Y-%m-%d").date() if fecha_str else date.today()
    except ValueError:
        d = date.today()

    start = datetime.combine(d, datetime.min.time())
    end = datetime.combine(d, datetime.max.time())

    registros = (
        RegistroAcceso.query
        .filter(RegistroAcceso.fecha_hora >= start, RegistroAcceso.fecha_hora <= end)
        .order_by(RegistroAcceso.fecha_hora.asc())
        .all()
    )

    # Generar CSV en memoria
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["fecha_hora", "matricula", "nombre", "tipo", "caseta"])

    for r in registros:
        writer.writerow([
            r.fecha_hora.strftime("%Y-%m-%d %H:%M:%S"),
            r.alumno.matricula if r.alumno else "",
            r.alumno.nombre if r.alumno else "",
            r.tipo,
            r.caseta
        ])

    mem = io.BytesIO(output.getvalue().encode("utf-8"))
    mem.seek(0)
    filename = f"reporte_{d.isoformat()}.csv"
    return send_file(mem, mimetype="text/csv", as_attachment=True, download_name=filename)