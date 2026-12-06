# ESCENARIO 2: Dosificación de presión en red de gas natural

presion = 1.0

for ciclo in range(10):

    if presion >= 6.0:
        print("CRITICO: Ruptura inminente. Abortar.")
        break

    if presion < 2.0:
        print("Accion: Inyectando presion a la red")
        presion += 0.5

    elif 2.0 <= presion <= 4.5:
        print("Accion: Flujo nominal estabilizado")
        presion += 0.1

    else:
        print("Accion: Purga de emergencia abierta")
        presion -= 0.8

    print("Ciclo:", ciclo + 1, "| Presion:", presion, "Bar")
    

    

