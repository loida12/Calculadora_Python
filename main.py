import Operaciones

print("CALCULADORA")

numero1 = float(input("Ingrese el primer número: "))
numero2 = float(input("Ingrese el segundo número: "))

print("\nOperaciones disponibles:")
print("suma")
print("resta")
print("multiplicacion")
print("division")

operacion = input("\nIngrese la operación que desea realizar: ").lower()

if operacion == "suma":
    resultado = Operaciones.sumar(numero1, numero2)
elif operacion == "resta":
    resultado = Operaciones.restar(numero1, numero2)
elif operacion == "multiplicacion":
    resultado = Operaciones.multiplicar(numero1, numero2)
elif operacion == "division":
    resultado = Operaciones.dividir(numero1, numero2)
else:
    resultado = "Operación no válida."

print("Resultado:", resultado)