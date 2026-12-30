from app.extensions import db
from app.models import Project, Step


def page(body="", css=""):
    """Arma una página HTML completa a partir del body y, opcionalmente, CSS."""
    style = f"\n  <style>\n{css}  </style>" if css else ""
    return f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>Mi tarjeta</title>{style}
</head>
<body>
{body}</body>
</html>"""


def seed_projects():
    if db.session.scalar(db.select(Project).filter_by(slug="tarjeta-de-presentacion")):
        return False  # ya existe, no duplicar

    body1 = "  <h1>Tu nombre</h1>\n"
    body2 = body1 + "  <p>Soy estudiante y me encanta programar.</p>\n"
    css3 = "    h1 {\n      color: tomato;\n    }\n"
    css4 = css3 + "    body {\n      background: #f3f4f6;\n      font-family: sans-serif;\n    }\n"

    project = Project(
        slug="tarjeta-de-presentacion",
        title="Tarjeta de presentación",
        description="Tu primera página web: una tarjeta con tu nombre, una descripción y estilo propio.",
        language="HTML y CSS",
        position=1,
    )

    project.steps = [
        Step(
            number=1,
            title="Tu título",
            instructions="Escribe un título que diga tu nombre usando la etiqueta h1, dentro del body.",
            starter_code=page("  <!-- Escribe aquí tu título con la etiqueta h1 -->\n\n"),
            hint_1="Un título principal se escribe entre <h1> y </h1>.",
            hint_2="Por ejemplo: <h1>Ana Pérez</h1>, pero con tu nombre.",
            solution=page(body1),
        ),
        Step(
            number=2,
            title="Un párrafo sobre ti",
            instructions="Debajo del título, agrega un párrafo corto que diga quién eres, con la etiqueta p.",
            starter_code=page(body1 + "  <!-- Agrega aquí un párrafo con la etiqueta p -->\n\n"),
            hint_1="Un párrafo se escribe entre <p> y </p>.",
            hint_2="Por ejemplo: <p>Soy estudiante y me encanta programar.</p>",
            solution=page(body2),
        ),
        Step(
            number=3,
            title="Dale color al título",
            instructions="Dentro de la etiqueta style, escribe una regla para h1 que cambie su color con la propiedad color.",
            starter_code=page(body2, "    /* Escribe aquí la regla CSS para el h1 */\n"),
            hint_1="Una regla CSS tiene la forma: selector { propiedad: valor; }",
            hint_2="Prueba con: h1 { color: tomato; }",
            solution=page(body2, css3),
        ),
        Step(
            number=4,
            title="Fondo y tipografía",
            instructions="Agrega una regla para body que cambie el color de fondo (background) y la fuente (font-family).",
            starter_code=page(body2, css3 + "    /* Agrega aquí la regla para body */\n"),
            hint_1="El selector para toda la página es body.",
            hint_2="Prueba con: body { background: #f3f4f6; font-family: sans-serif; }",
            solution=page(body2, css4),
        ),
    ]

    db.session.add(project)
    db.session.commit()
    return True