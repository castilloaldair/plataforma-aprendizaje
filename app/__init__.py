from flask import Flask
from config import Config


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    @app.context_processor
    def inject_app_name():
        return {"app_name": app.config["APP_NAME"]}

    from app import routes
    app.register_blueprint(routes.bp)

    return app