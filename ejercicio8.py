#IMPRIMIR LA TABLA DE MULTIPLICAR DE UN NUMERO DADO
print("****TABLA DE MULTIPLICAR****")

#DECLARA LAS VARIABLES
numero = int(input("Ingresa el numero deseado: "))

#Mostrar la tabla de multiplicar
for i in range(1, 11):
    print(numero, "x", i, "=", numero*i)
