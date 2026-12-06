# TAREA 3 - LENGUAJES INTERPRETADOS
# Escenario 3: Medidor de flujo ultrasonico TUF-2000M

modbus_tuf = {
    "0x01": {
        "register_name": "Caudal instantaneo",
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "register_name": "Velocidad del fluido",
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "register_name": "Totalizador positivo",
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}


def consultar_registro(consulta):
    consulta = " ".join(consulta.strip().lower().split())

    # Permite escribir 01, 0x01 o 0X01
    if consulta in ("01", "03", "09"):
        consulta = "0x" + consulta

    for direccion, datos in modbus_tuf.items():
        if consulta == direccion.lower():
            return direccion, datos

        nombre = datos["register_name"].lower()
        if consulta == nombre:
            return direccion, datos

    return None, None


def main():
    print("=" * 45)
    print("CONSULTA DE REGISTROS - TUF-2000M")
    print("=" * 45)

    for direccion, datos in modbus_tuf.items():
        print(direccion, "-", datos["register_name"])

    while True:
        consulta = input(
            "\nRegistro a consultar (o 'salir'): "
        ).strip()

        if consulta.lower() == "salir":
            print("Programa finalizado.")
            break

        if not consulta:
            print("Error: escribe una direccion o un nombre.")
            continue

        direccion, datos = consultar_registro(consulta)

        if datos is not None:
            print("\nConsulta valida.")
            print("--- INFORMACION DEL REGISTRO ---")
            print("Direccion:", direccion)
            print("Nombre:", datos["register_name"])
            print("Unidad:", datos["unit"])
            print("Multiplicador:", datos["multiplier"])
            print("Tipo Modbus:", datos["modbus_type"])
        else:
            print("\nConsulta erronea.")
            print("El registro no existe en el diccionario.")
            print("Intenta con 0x01, 0x03 o 0x09.")


if __name__ == "__main__":
    main()
