from google import genai

client = genai.Client(
    api_key=""
)

def sistema_experto_hibrido(
        riesgo,
        experiencia,
        horizonte,
        capital,
        nivel_riesgo,
        rentabilidad):

    # DIAGNÓSTICO
    if riesgo < 40 and experiencia < 40 and horizonte < 40:
        perfil = "Conservador"
    elif riesgo >= 70 and experiencia >= 70 and horizonte >= 70:
        perfil = "Agresivo"
    else:
        perfil = "Moderado"

    # PRIORIZACIÓN
    prioridad_valor = (
        capital +
        nivel_riesgo +
        rentabilidad
    ) / 3

    if prioridad_valor < 30:
        prioridad = "Baja"
    elif prioridad_valor < 60:
        prioridad = "Media"
    elif prioridad_valor < 80:
        prioridad = "Alta"
    else:
        prioridad = "Crítica"

    # RECOMENDACIÓN
    if perfil == "Conservador":

        if prioridad == "Baja":
            estrategia = "CDT"
        elif prioridad == "Media":
            estrategia = "Bonos"
        else:
            estrategia = "Fondo de inversión"

    elif perfil == "Moderado":

        if prioridad == "Baja":
            estrategia = "Bonos"
        elif prioridad == "Media":
            estrategia = "Fondo de inversión"
        elif prioridad == "Alta":
            estrategia = "Portafolio diversificado"
        else:
            estrategia = "Acciones"

    else:

        if prioridad == "Baja":
            estrategia = "Fondo de inversión"
        elif prioridad == "Media":
            estrategia = "Portafolio diversificado"
        else:
            estrategia = "Acciones"

    return perfil, prioridad, estrategia


def generar_explicacion(
        perfil,
        prioridad,
        estrategia):


    prompt = f"""
Eres un asesor financiero.

Perfil: {perfil}
Prioridad: {prioridad}
Estrategia: {estrategia}

Explica la recomendación en un máximo de 80 palabras.

No uses listas.
No uses títulos.
No uses Markdown.
Responde en un solo párrafo breve.
Explica de forma facil de entender
"""
    

    respuesta = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt
    )

    return respuesta.text