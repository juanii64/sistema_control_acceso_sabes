from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required

from app.database import db
from app.models.alumno import Alumno

alumnos_bp = Blueprint("alumnos", __name__, url_prefix="/alumnos")


@alumnos_bp.route("/")
@login_required
def listado():
    alumnos = Alumno.query.order_by(Alumno.matricula).all()
    return render_template("alumnos/listado.html", alumnos=alumnos)


@alumnos_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
def nuevo():
    if request.method == "POST":
        alumno = Alumno(
            matricula=request.form["matricula"].strip(),
            nombre=request.form["nombre"].strip(),
            carrera=request.form["carrera"].strip(),
            estado=request.form.get("estado", "activo")
        )
        db.session.add(alumno)
        db.session.commit()
        return redirect(url_for("alumnos.listado"))

    return render_template("alumnos/formulario.html", alumno=None)


@alumnos_bp.route("/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar(id):
    alumno = Alumno.query.get_or_404(id)

    if request.method == "POST":
        alumno.matricula = request.form["matricula"].strip()
        alumno.nombre = request.form["nombre"].strip()
        alumno.carrera = request.form["carrera"].strip()
        alumno.estado = request.form.get("estado", "activo")

        db.session.commit()
        return redirect(url_for("alumnos.listado"))

    return render_template("alumnos/formulario.html", alumno=alumno)






import csv
import io
from flask import flash
from sqlalchemy.exc import IntegrityError

from flask_login import login_required
from app.database import db
from app.models.alumno import Alumno

@alumnos_bp.route("/importar", methods=["GET", "POST"])
@login_required
def importar():
    if request.method == "POST":
        archivo = request.files.get("archivo")

        if not archivo or archivo.filename == "":
            flash("Debes seleccionar un archivo CSV", "danger")
            return redirect(url_for("alumnos.importar"))

        if not archivo.filename.lower().endswith(".csv"):
            flash("El archivo debe ser CSV", "danger")
            return redirect(url_for("alumnos.importar"))

        # Leer CSV
        stream = io.StringIO(archivo.stream.read().decode("utf-8"))
        reader = csv.DictReader(stream)

        requeridas = {"matricula", "nombre", "carrera"}
        if not requeridas.issubset(set(h.lower() for h in reader.fieldnames)):
            flash("El CSV debe contener los encabezados: matricula, nombre, carrera", "danger")
            return redirect(url_for("alumnos.importar"))

        insertados = 0
        omitidos = 0

        for row in reader:
            matricula = (row.get("matricula") or "").strip()
            nombre = (row.get("nombre") or "").strip()
            carrera = (row.get("carrera") or "").strip()

            if not matricula or not nombre:
                omitidos += 1
                continue

            # Evitar duplicados por matrícula
            if Alumno.query.filter_by(matricula=matricula).first():
                omitidos += 1
                continue

            alumno = Alumno(
                matricula=matricula,
                nombre=nombre,
                carrera=carrera,
                estado="activo"
            )
            db.session.add(alumno)
            try:
                db.session.commit()
                insertados += 1
            except IntegrityError:
                db.session.rollback()
                omitidos += 1

        flash(f"Importación finalizada. Insertados: {insertados}. Omitidos: {omitidos}.", "success")
        return redirect(url_for("alumnos.listado"))

    return render_template("alumnos/importar.html")
