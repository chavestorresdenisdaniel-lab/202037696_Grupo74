"""Registro optimizado de lecturas para monitoreo de presión hidráulica.

La lista se modifica directamente con append(), evitando copiar todo
el historial en cada lectura. La operación append tiene costo amortizado
O(1) en listas de Python.
"""


def registrar_lectura_presion(lectura_actual, historial_presion):
    """Agrega una lectura y reporta si la presión supera el umbral."""
    historial_presion.append(lectura_actual)

    if lectura_actual > 5.0:
        print("Presión alta")
    else:
        print("Presión estable")

    return historial_presion


def main():
    """Ejecuta una prueba sencilla del registro de presión."""
    historial_presion = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000
    registrar_lectura_presion(5.2, historial_presion)

    print(f"Total de lecturas almacenadas: {len(historial_presion)}")
    print(f"Última lectura: {historial_presion[-1]} bar")


if __name__ == "__main__":
    main()
