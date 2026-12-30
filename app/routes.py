from flask import Blueprint, redirect, render_template, url_for

from app.extensions import db
from app.models import Project, Step

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/proyectos")
def projects():
    projects = db.session.scalars(db.select(Project).order_by(Project.position)).all()
    return render_template("projects.html", projects=projects)


@bp.route("/proyectos/<slug>")
def project_detail(slug):
    project = db.first_or_404(db.select(Project).filter_by(slug=slug))
    return redirect(url_for("main.step", slug=project.slug, number=1))


@bp.route("/proyectos/<slug>/paso/<int:number>")
def step(slug, number):
    project = db.first_or_404(db.select(Project).filter_by(slug=slug))
    current = db.first_or_404(
        db.select(Step).filter_by(project_id=project.id, number=number)
    )
    return render_template(
        "editor.html",
        project=project,
        step=current,
        total_steps=len(project.steps),
        has_prev=number > 1,
        has_next=number < len(project.steps),
    )