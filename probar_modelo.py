
from modelo_sensor import LecturaSensor


def ejecutar_pruebas_unitarias():
    # Prueba 1: Temperatura óptima
    lectura_optima = LecturaSensor("LOTE-01", 5.2, 85.0)

    assert lectura_optima.estado_conservacion == "OPTIMO", \
        "Error en rango optimo"

    # Prueba 2: Riesgo de descomposición
    lectura_calor = LecturaSensor("LOTE-02", 9.1, 78.0)

    assert lectura_calor.estado_conservacion == \
        "ALERTA: RIESGO DE DESCOMPOSICION", "Error alerta calor"

    # Prueba 3: Riesgo de congelamiento
    lectura_frio = LecturaSensor("LOTE-03", 2.5, 90.0)

    assert lectura_frio.estado_conservacion == \
        "ALERTA: RIESGO DE CONGELAMIENTO", "Error alerta frio"

    print("==================================================")
    print(">>> TODAS LAS PRUEBAS UNITARIAS PASARON EXITOSAMENTE <<<")
    print("==================================================")


if __name__ == "__main__":
    ejecutar_pruebas_unitarias()
