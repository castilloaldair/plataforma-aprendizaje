import click

from app.extensions import db
from app.seed import seed_projects


def register_commands(app):
    @app.cli.command("init-db")
    def init_db():
        """Crea las tablas de la base de datos."""
        db.create_all()
        click.echo("Base de datos creada.")

    @app.cli.command("seed")
    def seed():
        """Carga los proyectos iniciales."""
        if seed_projects():
            click.echo("Proyectos cargados.")
        else:
            click.echo("Los proyectos ya existían.")