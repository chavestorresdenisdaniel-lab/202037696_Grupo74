# ESCENARIO 3: Control de historial de presión
# Versión optimizada bajo el estándar PEP 8

def registrar_lectura_presion(lectura_actual, historial_presion):
    """Registra una lectura y verifica si la presión es alta."""
    historial_presion.append(lectura_actual)

    if lectura_actual > 5.0:
        print("Presión alta")
    else:
        print("Presión estable")


def main():
    historial_presion = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000
    registrar_lectura_presion(5.2, historial_presion)


if __name__ == "__main__":
    main()
