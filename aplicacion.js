async function enviarTelemetria() {
  const caja = document.getElementById("cajaResultado");
  const resEstado = document.getElementById("resEstado");
  const resIA = document.getElementById("resIA");

  caja.style.display = "block";
  resEstado.innerText = "Procesando...";
  resIA.innerText = "Consultando al modelo de Inteligencia Artificial...";

  const payload = {
    lote: document.getElementById("lote").value,
    temperatura: parseFloat(document.getElementById("temperatura").value),
    humedad: parseFloat(document.getElementById("humedad").value)
  };

  try {
    // Puedes cambiar esta URL por tu enlace de Render cuando lo subas a la nube
    const respuesta = await fetch("http://127.0.0.1:5000/telemetria", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    const data = await respuesta.json();

    if (!respuesta.ok) {
      resEstado.innerText = "Error en la solicitud";
      resIA.innerText = data.error || "No se pudo procesar la lectura.";
      return;
    }

    resEstado.innerText = data.datos_guardados.estado;
    resIA.innerText = data.datos_guardados.recomendacion_ia;
  } catch (error) {
    resEstado.innerText = "Error de conexión";
    resIA.innerText = "Verifica que el servidor Flask (python app.py) esté encendido.";
  }
}