import os
from flask import Flask
from .extensions import db, ma, jwt, bcrypt, login_manager, migrate
from . import models


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)

    # -----------------------------------------------------------
    # HABILITAR CORS PARA TODO EL BACKEND
    # -----------------------------------------------------------
    from flask_cors import CORS
    CORS(app,
         resources={r"/api/*": {"origins": "*"}},
         supports_credentials=True,
         allow_headers=["Content-Type", "Authorization"],
         methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"]
    )

    # -----------------------------------------------------------
    # CONFIGURACIÓN
    # -----------------------------------------------------------

    if test_config is None:
        from config import Config
        app.config.from_object(Config)

    # Crear carpeta instance
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # -----------------------------------------------------------
    # INICIALIZAR EXTENSIONES
    # -----------------------------------------------------------
    db.init_app(app)
    ma.init_app(app)
    jwt.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    # Crear BD si no existe
    with app.app_context():
        db.create_all()

    # -----------------------------------------------------------
    # BLUEPRINT PRINCIPAL DE API
    # -----------------------------------------------------------
    from .api_routes import api_bp
    app.register_blueprint(api_bp)

    # Home
    @app.route('/')
    def home():
        return {
            "project": "MiniBlog API",
            "version": "1.0",
            "status": "OK",
            "endpoints": {
                "login": "/api/login",
                "register": "/api/register",
                "posts": "/api/posts",
                "categories": "/api/categories",
                "comments": "/api/comments/<id>",
                "users": "/api/users"
            }
        }

    return app


app = create_app()


# -----------------------------------------------------------
# AGREGAR HEADERS CORS A TODAS LAS RESPUESTAS
# (ESTO ERA LO QUE TE FALTABA)
# -----------------------------------------------------------
@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
    return response





