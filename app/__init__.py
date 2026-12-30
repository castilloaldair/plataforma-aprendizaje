from flask import Flask
from config import Config
from app.extensions import db
from app.commands import register_commands


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    from app import models  # noqa: F401  (necesario para que SQLAlchemy conozca las tablas)

    register_commands(app)

    @app.context_processor
    def inject_app_name():
        return {"app_name": app.config["APP_NAME"]}

    from app import routes
    app.register_blueprint(routes.bp)

    return app