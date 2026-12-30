from app.extensions import db


class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(80), unique=True, nullable=False)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=False)
    language = db.Column(db.String(30), nullable=False)
    position = db.Column(db.Integer, default=0)

    steps = db.relationship(
        "Step",
        backref="project",
        order_by="Step.number",
        cascade="all, delete-orphan",
    )


class Step(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey("project.id"), nullable=False)
    number = db.Column(db.Integer, nullable=False)
    title = db.Column(db.String(120), nullable=False)
    instructions = db.Column(db.Text, nullable=False)
    starter_code = db.Column(db.Text, nullable=False)
    hint_1 = db.Column(db.Text)
    hint_2 = db.Column(db.Text)
    solution = db.Column(db.Text)

    __table_args__ = (db.UniqueConstraint("project_id", "number"),)