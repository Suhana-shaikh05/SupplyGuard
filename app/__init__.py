
import os

from flask import Flask

from app.routes.main import main
from app.routes.auth import auth

from app.database import init_db


def create_app(data_dir=None):

    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.environ.get(
        "SUPPLYGUARD_SECRET_KEY",
        "supplyguard-development-key-change-before-deployment"
    )

    app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024

    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    if data_dir:
        data_dir = os.path.abspath(data_dir)

        app.config["DATABASE"] = os.path.join(
            data_dir, "instance", "supplyguard.db"
        )
        app.config["UPLOAD_FOLDER"] = os.path.join(
            data_dir, "uploads"
        )
        app.config["REPORT_FOLDER"] = os.path.join(
            data_dir, "reports"
        )

        os.makedirs(os.path.dirname(app.config["DATABASE"]), exist_ok=True)
        os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
        os.makedirs(app.config["REPORT_FOLDER"], exist_ok=True)

    init_db(app)

    app.register_blueprint(main)
    app.register_blueprint(auth)

    return app
