from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user

from app.models.user import User

# Blueprint de autenticación
auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """
    Pantalla de inicio de sesión
    """
    if current_user.is_authenticated:
        return redirect(url_for("caseta.vista_caseta"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if not username or not password:
            flash("Ingrese usuario y contraseña", "danger")
            return render_template("auth/login.html")

        user = User.query.filter_by(username=username).first()

        if user is None:
            flash("Usuario no encontrado", "danger")
            return render_template("auth/login.html")

        if not user.activo:
            flash("Usuario inactivo. Contacte a TI.", "danger")
            return render_template("auth/login.html")

        if not user.check_password(password):
            flash("Contraseña incorrecta", "danger")
            return render_template("auth/login.html")

        login_user(user)
        flash("Bienvenido al sistema", "success")
        return redirect(url_for("caseta.vista_caseta"))

    return render_template("auth/login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    """
    Cierre de sesión
    """
    logout_user()
    flash("Sesión cerrada correctamente", "info")
    return redirect(url_for("auth.login"))