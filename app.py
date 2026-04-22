from flask import Flask, request, jsonify
from flask_cors import CORS  # 👈 IMPORTANTE

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})  # 👈 SOLUCIÓN CORS

# 🔹 Respuestas predefinidas (10 preguntas)
respuestas_opciones = {
    "1": "El proyecto trata sobre el desarrollo de una app híbrida llamada HospyAries para gestionar el Hotel 2 Aries.",
    "2": "El objetivo es digitalizar la gestión del hotel: reservaciones, clientes y habitaciones.",
    "3": "Resuelve problemas como errores en cuadernos, pérdida de información y dificultad para consultar disponibilidad.",
    "4": "Se utilizan React, Supabase y Visual Studio Code.",
    "5": "Permite gestionar clientes, reservaciones, habitaciones, ventas y reportes con KPIs.",
    "6": "El hotel maneja habitaciones unipersonales, matrimoniales, dobles y triples.",
    "7": "Las reservaciones se registran asignando clientes y habitaciones disponibles.",
    "8": "Sí, el sistema genera reportes de ingresos, ocupación y rendimiento del hotel.",
    "9": "No incluye pagos en línea ni integración con plataformas externas en su versión inicial.",
    "10": "El sistema es usado por administradores, recepcionistas y clientes."
}

def responder(pregunta):
    pregunta = pregunta.lower().strip()

    # 🔹 Si el usuario manda número (1-10)
    if pregunta in respuestas_opciones:
        return respuestas_opciones[pregunta]

    # 🔹 Respuestas naturales
    if "hola" in pregunta:
        return "Hola 👋 puedo ayudarte con el proyecto HospyAries. Puedes elegir una opción del 1 al 10 o preguntarme."

    if "de que trata" in pregunta:
        return respuestas_opciones["1"]

    if "objetivo" in pregunta:
        return respuestas_opciones["2"]

    if "problema" in pregunta:
        return respuestas_opciones["3"]

    if "tecnologia" in pregunta:
        return respuestas_opciones["4"]

    if "funcion" in pregunta:
        return respuestas_opciones["5"]

    if "habitacion" in pregunta:
        return respuestas_opciones["6"]

    if "reserv" in pregunta:
        return respuestas_opciones["7"]

    if "reporte" in pregunta or "kpi" in pregunta:
        return respuestas_opciones["8"]

    if "limitacion" in pregunta:
        return respuestas_opciones["9"]

    if "usuario" in pregunta or "quien usa" in pregunta:
        return respuestas_opciones["10"]

    if "que puedes hacer" in pregunta or "que haces" in pregunta:
        return "Puedo responder preguntas sobre el proyecto HospyAries o puedes usar las opciones del 1 al 10."

    # 🔹 Default
    return "Solo puedo responder sobre el proyecto HospyAries. Intenta con otra pregunta o usa las opciones del 1 al 10."

# 🔹 Endpoint principal del chatbot
@app.route("/chat", methods=["POST", "OPTIONS"])  # 👈 IMPORTANTE para CORS
def chat():
    data = request.get_json() or {}

    # 👇 Compatible con ambos (frontend viejo y nuevo)
    pregunta = data.get("pregunta") or data.get("message", "")

    respuesta = responder(pregunta)

    return jsonify({
        "respuesta": respuesta,
        "reply": respuesta  # 👈 compatibilidad extra
    })

# 🔹 Endpoint para obtener las 10 preguntas
@app.route("/opciones", methods=["GET"])
def opciones():
    return jsonify(respuestas_opciones)

# 🔹 Home
@app.route("/")
def home():
    return "Chatbot HospyAries activo 🚀"

if __name__ == "__main__":
    app.run(debug=True)