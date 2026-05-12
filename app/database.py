from flask_sqlalchemy import SQLAlchemy

# Instancia global de SQLAlchemy
# Se inicializa en main.py con init_app(app)
db = SQLAlchemy()
