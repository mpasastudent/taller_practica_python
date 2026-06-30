#Calculadora de edad
print("****CALCULA TU EDAD****")
#declaramos la variable
año_nacimiento = int(input("Ingrese su año de nacimiento: "))
año_actual = 2026

#Hacemos el calculo de la edad
if año_nacimiento < año_actual:
    edad = año_actual - año_nacimiento
    print("Su edad es: ", edad)
elif año_nacimiento <=  año_actual:
    print("Elija una fecha correcta")



