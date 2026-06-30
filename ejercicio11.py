import random

#JUGAMOS PIEDRA PAPEL O TIJERA
print("****JUEGA PIEDRA, PAPEL O TIJERA****")
accion_jugador = input("Selecciona tu accion: (piedra, papel o tijera): ")

acciones_posibles = ["piedra", "papel", "tijera"]
accion_pc = random.choice(acciones_posibles)

if accion_jugador == accion_pc:
    print(f"Ambos seleccionaron {accion_jugador}. Empatan")
elif accion_jugador == "piedra":
    if accion_pc == "tijera":
        print("Piedra rompe tijera. Gana el jugador!")
    else:
        print("Papel cubre piedra. Perdiste")
elif accion_jugador == "papel":
    if accion_pc == "piedra":
        print("Papel cubre piedra. Gana el jugador!")
    else:
        print("Tijera corta papel. Perdiste")
elif accion_jugador == "tijera":
    if accion_pc == "papel":
        print("Tijera corta papel.. Gana el jugador!")
    else:
        print("Piedra rompe tijera. Perdiste")

