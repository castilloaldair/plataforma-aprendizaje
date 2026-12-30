class Config:
    # Nombre de la plataforma. Cambiarlo aquí lo cambia en todo el sitio.
    APP_NAME = "Plataforma"

    # SQLite: se guarda en instance/app.db
    SQLALCHEMY_DATABASE_URI = "sqlite:///app.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False