import random
print("****JUEGO DE ADIVINANZA****")
print("Adivina un numero al azar")

#Declaramos la variable
menor =int(input("Pon el numero mas bajo del rango: "))
mayor =int(input("Pon el numero mas alto del rango: "))
print("Tienes 5 chances para adivinar entre los numeros que ingresaste.")

#Numero que debes adivinar
numero = random.randint(menor, mayor)

#Intentos en total
chances = 5
#Contador de intentos
contador = 0

#Calcular los intentos
while contador < chances:
    contador += 1
    intento = int(input("Ingresa tu intento; "))

    if intento == numero:
        print(f"Felicidades! El numero es {numero}. Solo usaste {contador} intentos.")
        break
    elif contador >= chances and intento !=numero:
        print(f"Lo siento! El numero era {numero}")
    elif intento > numero:
        print("Tu numero es muy alto. Intentalo de nuevo.")
    elif intento < numero:
        print("Tu numero es muy bajo. Intentalo de nuevo.")

