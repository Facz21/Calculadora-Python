
def menu(): #Declaramos esta función para mostrar el menú de operaciones
    print("-"*50)
    print("****CALCULADORA****")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicación")
    print("4. Dividir")
    print("5. Salir")
    print("-"*50)

def pedir_numero(mensaje): #Esta función valida que ingresemos numeros solamente
    entrada = input(mensaje)
    try:
        return float(entrada)
    except ValueError:
        print("Error: debes ingresar un número valido.")
        return None

def sumar(): #Función de sumar que usa la función 
    num1 = pedir_numero("Ingrese el prímer número: ")
    num2 = pedir_numero("Ingrese el segundo número: ")
    if num1 is not None and num2 is not None:
        print(f"El resultado de la suma es: {num1 + num2}")

def restar():
    num1 = pedir_numero("Ingrese el prímer número: ")
    num2 = pedir_numero("Ingrese el segundo número: ")
    if num1 is not None and num2 is not None:
        print(f"El resultado de la resta es: {num1 - num2}")

def dividir():
    num1 = pedir_numero("Ingrese el prímer número: ")
    num2 = pedir_numero("Ingrese el segundo número: ")
    if num1 is not None and num2 is not None and num2 != 0:
        print(f"El resultado de la división es: {num1 / num2}")
    else:
        print("Ingrese un formato valido para la división.") 

def calculadora(opcion = None):
    menu()
    opcion = input("Seleccipone una opción: ")
    if opcion == "1":
        print("-"*50)
        sumar()
        print("-"*50)
        calculadora()
    elif opcion == "2":
        print("-"*50)
        restar()
        print("-"*50)
        calculadora()
    elif opcion == "4":
        print("-"*50)
        dividir()
        print("-"*50)
        calculadora()
    elif opcion == "5":
        print("Cerrando aplicación.")
    else:
        print("-"*50)
        print("Ingrese una opción valida 1, 2, 3. ")
        print("-"*50)
        calculadora()

calculadora() 