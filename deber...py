# # # 10-. Determinar si un número es positivo, negativo o cero.
# numero=int(input("ingrese un numero"))
# if numero>0:
#     print("el numero es positivo")
# elif numero<0:
#    print("el numero es negativo")
# else:
#    print("el numero es cero")
from operator import truediv


# # # 11-. Calcular descuento según monto de compra. (< $100 = 0% desc., entre >100 y < 150 =
# # # 10% desc., >150 = 15% desc.)
# compra=int(input("ingrese su monto de compra"))
# if compra<100:
#     descuento=0
# elif compra>100 and compra<150:
#     descuento=compra*0.10
# else:
#     descuento=compra*0.15
# total=compra-descuento
# print("descuento:", descuento)
# print("total a pagar:", total)

# # # 12-. Solicite al usuario su edad, valide que la edad sea un número positivo y muestre la
# # # categoría a la que pertenece. (Niño 0 a 12 años, Joven 13 a 17, Adulto 18 en adelante)
# edad=int(input("ingrese su edad "))
# if edad<0:
#     print("la edad debe ser un numero positivo")
# elif edad>=0 and edad <=12:
#     print("categoria: niño")
# elif edad>=13 and edad<=17:
#     print("categoria: joven")
# else:
#     print("categoria: adulto")

# #13-. Defina un usuario y contraseña si mulando los registros de una BD. Solicite al usuario
# # que por teclado ingrese un usuario y una contraseña. Presentar el usuario tiene Acceso
# # Concedido o Denegado.
# usario_us= "hola"
# contraseña_us= "1234"
# usuario= input("ingrese el usuario")
# contraseña=input("ingrese la contraseña")
# if usuario== usario_us and contraseña==contraseña_us:
#     print("acceso concedido")
# else:
#     print("acceso denegado")

# 14-. Presentar un Menú con opciones básicas. Solicitar al usuario que elija una opción,
# presentar la funcionalidad seleccionada o caso contrario presentar mensaje de error.
# print(""""menu""")
# print("1.SALUDAR")
# print("2. MOSTRAR FECHA")
# print("3. SALIR")

# opcion=int(input('escoja una opcion'))
# if opcion==1:
#     print("hola bienvenido")
# elif opcion==2:
#     print("10/5/2026")
# elif opcion==3:
#     print(" saliendo del programa ")
# else:
#     print("ERROR ")
#
# #15-.Validar si un año es bisiesto.
# anio=int(input("ingrese un año"))
# if (anio % 4==0 and anio% 100 !=0) or (anio % 400==0):
#     print("el año es bisiesto")
# else:
#     print("el año no es bisiesto")

# 16-.Calcular el mayor de 3 números.
# num1=int(input("ingrese el primer numero"))
# num2=int(input("ingrese el segundo numero"))
# num3=int(input("ingrese el tercer numero"))
# if num1>=num2 and num1>=num3:
#     mayor = num1
# elif num2>=num1 and num2>=num3:
#     mayor = num2
# else:
#     mayor = num3
# print(" el numero mayor es", mayor)

#17-.Un docente necesita evaluar el rendimiento de sus estudiantes. Solicite la nota de un
# estudiante (0 a 10), valide que esté dentro del rango correcto y Muestre la letra y el
# mensaje correspondiente.
# nota=int(input("ingrese su nota"))
# if  nota<0 or nota>10:
#    print("ERRO: La nota debe estar entre 0 y 10")
# elif nota>=9 and nota<=10:
#     print("A- excelente")
# elif nota>=7 and nota<9:
#     print("B- BUENO")
# elif nota>=5 and nota<7:
#     print("C- REGULAR")
# elif nota>=0 and nota<5:
#    print("D- REPROBADO")

#18-.Usar operador ternario para validar acceso.
# usuario=input("ingrese su usario")
# contraseña=input("ingrese su contraseña")
#
# usuario_tr="equide"
# contraseña_tr="123"
#
# mensaje=" acceso concedido" if usuario==usuario_tr and contraseña==contraseña_tr else "aceeso denegado"
# print(mensaje)

#19-.Mostrar números del 1 al 10 con for.
# for i in range(1,11):
#    print(i)

#20-.Sumar números ingresados por el usuario hasta que el usuario ingrese 0 (while).
# suma=0
# number=int(input("ingrese un numero(0 termina)"))
# while number !=0:
#    suma=suma+number
#    number=int(input("ingrese un numero(0 termina)"))
# print("la suma total es", suma)

#21-.Solicite al usuario ingresar un número por teclado y presente la tabla de multiplicar de ese número.

# tabla=int(input("ingrese un numero para la tabla"))
# print("tabla de multiplicar del", tabla)
# for i in range(1,11):
#     print(tabla,"x", i, "=",tabla*i )
#

#22-. Solicitar ingresar al usuario un valor numérico (este será la longitud de un arreglo),
# posterior solicitar al usuario que ingrese la cantidad de valores dentro del arreglo.
# Contar y presentar cuántos números positivos ingresa el usuario.
# longitud=int(input("ingrese la longitud del arreglo"))
# arreglo=[]
# positivo=0
# for i in range(longitud):
#     numero=int(input("ingres numero"))
#     arreglo.append(numero)
#     if numero>0:
#         positivo+=1
# print('la cantidad de numeros positvo', positivo)

# 23. Definir un número. Solicitar al usuario que inserte un número hasta adivinar número
# (con intentos limitados). Brindar pistas de que tan cerca está el número, si el usuario se
# ha pasado o si está antes del valor.
# nm=2
# intentos=3
# int(input("ingrese un numero"))
#
# while intentos>0:
#     numero=int(input("adivine el numero"))
#     if numero==nm:
#      print("¡correcto! adivinaste el numero")
#      break
#     elif numero>nm:
#          print("te pasaste del numero")
#     else:
#         print("estas por debajo del numero")
# intentos-=1
# print("intentos restantes", intentos)
# if intentos==0:
#    print(" se acabaron los intentops")


#24-. Crear función para calcular promedio.
# def calcular_promedio(n1,n2,n3):
#     promedio=(n1+n2+n3)/3
#     return promedio
# n1=int(input("ingrese el primer numero"))
# n2=int(input("ingrese el segundo numero"))
# n3=int(input("ingrese el tercer numero"))
# resultado=calcular_promedio(n1,n2,n3)
# print("el resultado es:", resultado)

#25-. Función que determine si un número es primo.
# def es_primo(numero):
#     if numero<=1:
#       return False
#
#     for i in range(2, numero):
#         if numero % i==0:
#           return False
#
#         return True
#
# num= int(input("ingrese un numero"))
# if es_primo(num):
#     print("el numero es primo")
# else:
#     print("el numero no es primo")










