
import os

from flask import Flask

from app.routes.main import main
from app.routes.auth import auth

from app.database import init_db


def create_app():

    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.environ.get(
        "SUPPLYGUARD_SECRET_KEY",
        "supplyguard-development-key-change-before-deployment"
    )

    app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024

    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    init_db(app)

    app.register_blueprint(main)
    app.register_blueprint(auth)

    return app
