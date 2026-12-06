"""Simulación de dosificación de presión en una red de gas natural.

Escenario académico 2: transductor XMLP010BC71F.
Los umbrales se toman del trabajo de la Tarea 2 y no deben utilizarse
como lógica de seguridad en una instalación real.
"""


def simular_control(presion_inicial=1.0, max_ciclos=10):
    """Simula la respuesta del sistema ante cambios de presión."""
    presion = presion_inicial

    for ciclo in range(max_ciclos):
        if presion >= 6.0:
            print("CRÍTICO: Ruptura inminente. Abortar.")
            break

        if presion < 2.0:
            print("Acción: Inyectando presión a la red")
            presion += 0.5
        elif 2.0 <= presion <= 4.5:
            print("Acción: Flujo nominal estabilizado")
            presion += 0.1
        else:
            print("Acción: Purga de emergencia abierta")
            presion -= 0.8

        print(f"Ciclo: {ciclo + 1} | Presión: {presion:.2f} bar")

    return presion


if __name__ == "__main__":
    simular_control()
