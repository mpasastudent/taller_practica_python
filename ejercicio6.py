#FIZZBUZZ Imprime numeros del 1 al 100
print("****IMPRIME LA LISTA 1-100****")

#Declarar la lista y calcular
i = 0
for i in range(0,100):
    if i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    elif i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    else:
        print(i)



