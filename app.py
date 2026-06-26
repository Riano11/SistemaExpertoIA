from flask import Flask, render_template, request
from sistema_experto import (
    sistema_experto_hibrido,
    generar_explicacion
)

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def inicio():

    perfil = None
    prioridad = None
    estrategia = None
    explicacion = None

    color_perfil = ""
    color_prioridad = ""

    if request.method == "POST":

        riesgo = int(request.form["riesgo"])
        experiencia = int(request.form["experiencia"])
        horizonte = int(request.form["horizonte"])

        capital = int(request.form["capital"])
        nivel_riesgo = int(request.form["nivel_riesgo"])
        rentabilidad = int(request.form["rentabilidad"])

        perfil, prioridad, estrategia = sistema_experto_hibrido(
            riesgo,
            experiencia,
            horizonte,
            capital,
            nivel_riesgo,
            rentabilidad
        )

        try:

            print("Generando explicación con Gemini...")

            explicacion = generar_explicacion(
                perfil,
                prioridad,
                estrategia
            )

            print("Explicación generada correctamente")

        except Exception as e:

            print("ERROR GEMINI:")
            print(e)

            explicacion = f"Error al generar explicación: {e}"

        # Colores del perfil

        if perfil == "Conservador":
            color_perfil = "perfil-conservador"

        elif perfil == "Moderado":
            color_perfil = "perfil-moderado"

        else:
            color_perfil = "perfil-agresivo"

        # Colores de prioridad

        if prioridad == "Baja":
            color_prioridad = "prioridad-baja"

        elif prioridad == "Media":
            color_prioridad = "prioridad-media"

        elif prioridad == "Alta":
            color_prioridad = "prioridad-alta"

        else:
            color_prioridad = "prioridad-critica"

    return render_template(
        "index.html",
        perfil=perfil,
        prioridad=prioridad,
        estrategia=estrategia,
        explicacion=explicacion,
        color_perfil=color_perfil,
        color_prioridad=color_prioridad
    )


if __name__ == "__main__":
    app.run(debug=True)