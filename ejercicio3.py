#Determinar numero par o impar
print("****PAR O IMPAR****")

#Declarar variable
numero = int(input("Ingrese su numero: "))

#Calcular si es par o impar
print(numero % 2)
if numero % 2 == 0:
    print(" Su numero: ", numero, "es par")
else:
    print(" Su numero: ", numero, "es impar")

