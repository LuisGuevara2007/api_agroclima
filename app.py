
import os

from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

from modelo_sensor import LecturaSensor
from servicio_ia import generar_recomendacion_agronomica

# Cargar variables de entorno locales
load_dotenv()

# Inicializar aplicación Flask
servidor_web = Flask(__name__)

# Permitir conexiones desde aplicaciones externas
CORS(servidor_web)

# Historial temporal de lecturas
historial_lecturas = []


# ==========================================
# RUTA PRINCIPAL
# ==========================================

@servidor_web.route("/", methods=["GET"])
def ruta_principal():

    return jsonify({
        "empresa": os.environ.get(
            "NOMBRE_EMPRESA",
            "AgroClima IA"
        ),
        "estado": "Servicio Operativo",
        "modo": os.environ.get(
            "MODO_SISTEMA",
            "LOCAL"
        )
    }), 200


# ==========================================
# CONSULTAR HISTORIAL DE TELEMETRÍA
# ==========================================

@servidor_web.route("/telemetria", methods=["GET"])
def consultar_telemetria():

    return jsonify(historial_lecturas), 200


# ==========================================
# REGISTRAR UNA NUEVA LECTURA
# ==========================================

@servidor_web.route("/telemetria", methods=["POST"])
def registrar_telemetria():

    datos = request.get_json(silent=True)

    if not datos:
        return jsonify({
            "error": "Se requiere un objeto JSON válido"
        }), 400

    if "temperatura" not in datos or "humedad" not in datos:
        return jsonify({
            "error": "Datos incompletos"
        }), 400

    try:

        lectura = LecturaSensor(
            identificador_lote=datos.get(
                "lote",
                "LOTE-OLMOS-01"
            ),
            valor_temperatura=datos["temperatura"],
            valor_humedad=datos["humedad"]
        )

        # Procesar lectura del sensor
        resultado_sensor = lectura.convertir_a_diccionario()

        # Generar recomendación agronómica
        consejo_ia = generar_recomendacion_agronomica(
            lote=resultado_sensor["identificador_lote"],
            temperatura=resultado_sensor["temperatura"],
            humedad=resultado_sensor["humedad"],
            estado_alerta=resultado_sensor["estado"]
        )

        # Incorporar recomendación al resultado
        resultado_sensor["recomendacion_ia"] = consejo_ia

        # Guardar lectura en historial
        historial_lecturas.append(resultado_sensor)

        return jsonify({
            "mensaje": "Lectura procesada correctamente",
            "datos_guardados": resultado_sensor
        }), 201

    except (ValueError, TypeError, KeyError) as error:

        return jsonify({
            "error": "No se pudo procesar la lectura",
            "detalle": str(error)
        }), 400


# ==========================================
# INICIO DEL SERVIDOR
# ==========================================

if __name__ == "__main__":

    puerto = int(
        os.environ.get(
            "PORT",
            os.environ.get("PUERTO_LOCAL", 5000)
        )
    )

    servidor_web.run(
        host="0.0.0.0",
        port=puerto,
        debug=False
    )
