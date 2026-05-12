from flask import Flask
from flask_login import LoginManager

from config import Config
from app.database import db

# Importación de rutas (se registran después)
from app.routes.auth_routes import auth_bp
from app.routes.caseta_routes import caseta_bp
from app.routes.alumnos_routes import alumnos_bp
from app.routes.reportes_routes import reportes_bp


def create_app():
    """
    Fábrica de la aplicación Flask
    Sistema de Control de Acceso - SABES Comonfort
    """
    app = Flask(
    __name__,
    template_folder="app/templates",
    static_folder="app/static"
    )

    app.config.from_object(Config)

    # Inicializar base de datos
    db.init_app(app)

    # Login manager (autenticación)
    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.init_app(app)

    # Cargar usuario para Flask-Login
    from app.models.user import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Registrar Blueprints (rutas del sistema)
    app.register_blueprint(auth_bp)
    app.register_blueprint(caseta_bp)
    app.register_blueprint(alumnos_bp)
    app.register_blueprint(reportes_bp)

    return app


# Crear instancia de la app
app = create_app()


    # C



if __name__ == "__main__":
    app.run(debug=True)