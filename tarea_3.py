"""Consulta de registros Modbus del medidor ultrasónico TUF-2000M.

El mapa es una representación académica basada en la Tarea 3.
Verifique direcciones, escalas, tipos y funciones en el manual exacto
del equipo antes de utilizarlo en una instalación real.
"""

MODBUS_TUF = {
    "0x01": {
        "register_name": "Caudal instantáneo",
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding",
    },
    "0x03": {
        "register_name": "Velocidad del fluido",
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input",
    },
    "0x09": {
        "register_name": "Totalizador positivo",
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding",
    },
}


def consultar_registro(consulta):
    """Busca un registro por dirección hexadecimal o nombre."""
    consulta = " ".join(consulta.strip().lower().split())

    if consulta in ("01", "03", "09"):
        consulta = f"0x{consulta}"

    for direccion, datos in MODBUS_TUF.items():
        nombre = datos.get("register_name", "").lower()
        if consulta in (direccion.lower(), nombre):
            return direccion, datos

    return None, None


def mostrar_registro(direccion, datos):
    """Muestra los campos disponibles de un registro."""
    print("\nConsulta válida")
    print(f"Dirección: {direccion}")
    print(f"Nombre: {datos.get('register_name', 'No disponible')}")
    print(f"Unidad: {datos.get('unit', 'No disponible')}")
    print(f"Multiplicador: {datos.get('multiplier', 'No disponible')}")
    print(f"Tipo Modbus: {datos.get('modbus_type', 'No disponible')}")


def main():
    """Ejecuta la interfaz de consulta por consola."""
    print("=" * 45)
    print("CONSULTA DE REGISTROS - TUF-2000M")
    print("=" * 45)

    for direccion, datos in MODBUS_TUF.items():
        print(f"{direccion} - {datos['register_name']}")

    while True:
        consulta = input("\nRegistro a consultar (o 'salir'): ").strip()

        if consulta.lower() == "salir":
            print("Programa finalizado.")
            break

        if not consulta:
            print("Error: escribe una dirección o un nombre.")
            continue

        direccion, datos = consultar_registro(consulta)

        if datos is None:
            print("Consulta errónea: el registro no existe.")
            print("Intenta con 0x01, 0x03 o 0x09.")
            continue

        mostrar_registro(direccion, datos)


if __name__ == "__main__":
    main()
