#SUMAR LOS DIGITOS DE UN NUMERO ENTERO
print("****SUMAR DIGITOS DE UN NUMERO****")

#Declaramos variables
numero = int(input("Ingrese su numero entero: "))
suma = 0

#Calculamos la suma de los digitos
while numero > 0:
    suma += numero % 10
    numero //= 10 
print(suma)
