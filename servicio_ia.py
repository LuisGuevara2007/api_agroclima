import os


def _recomendacion_local(lote, temperatura, humedad, estado_alerta):
    """Reglas agronómicas de respaldo cuando no hay API de IA o falla la red."""
    alertas = []

    if temperatura <= 12.0:
        alertas.append(
            f"Temperatura baja ({temperatura}°C) en {lote}: vigilar estrés por frío en cultivos sensibles y ajustar riego temprano."
        )
    elif temperatura >= 32.0:
        alertas.append(
            f"Temperatura alta ({temperatura}°C) en {lote}: riesgo de golpe de calor y alta evapotranspiración; priorizar riego tecnificado."
        )
    else:
        alertas.append(
            f"Temperatura ({temperatura}°C) dentro de rango moderado para {lote}."
        )

    if humedad < 40.0:
        alertas.append(
            f"Humedad relativa baja ({humedad}%): revisar humedad del suelo y evitar déficit hídrico."
        )
    elif humedad > 85.0:
        alertas.append(
            f"Humedad relativa alta ({humedad}%): monitorear ventilación y prevención de hongos."
        )
    else:
        alertas.append(f"Humedad relativa ({humedad}%) estable.")

    if estado_alerta and str(estado_alerta).upper() not in ("NORMAL", "OK", "OPTIMO"):
        alertas.append(f"Estado reportado: {estado_alerta}.")

    return " ".join(alertas)


def generar_recomendacion_agronomica(lote, temperatura, humedad, estado_alerta):
    """Genera una recomendación agronómica usando Gemini si hay API key, o respaldo local."""
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return _recomendacion_local(lote, temperatura, humedad, estado_alerta)

    try:
        from google import genai

        client = genai.Client(api_key=api_key)
        prompt = (
            "Eres un ingeniero agrónomo especialista en agroindustria en Lambayeque, Perú. "
            "Da una recomendación breve (máximo 2 oraciones, en español) basada en esta telemetría:\n"
            f"- Lote: {lote}\n"
            f"- Temperatura: {temperatura} °C\n"
            f"- Humedad: {humedad} %\n"
            f"- Estado del sensor: {estado_alerta}"
        )
        respuesta = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        texto = (respuesta.text or "").strip()
        if texto:
            return texto
    except Exception:
        pass

    return _recomendacion_local(lote, temperatura, humedad, estado_alerta)