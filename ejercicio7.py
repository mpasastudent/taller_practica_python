#Verificador de numeros primos
print("****VERIFICA SI TU NUMERO ES PRIMO****")

#Declaramos las variables
numero = int(input("Ingrese su numero: "))

#Chequeamos si es primo o no
if numero > 1:
    for i in range(2, numero):
        if numero % i == 0:
            print(f"{numero} no es un numero primo")
            print(i, "por", numero/i, "es", numero)
            break
    else:
        print(f"{numero} es un numero primo")
    
