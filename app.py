def menu():
    print("\n\nMenú de opciones:")
    print("1. Sumar")
    print("2. Restar")
    print("3. Dividir")
    print("4. Multiplicación")
    print("5. Salir")
    op = input("Seleccione una opción: ")
    return op
def solicitar_numero(mensaje):
    while True:
        try:
            val = float(input(mensaje))
            return val
        except ValueError:
            print("❌ Error: Debes ingresar un valor numérico. Inténtalo de nuevo.")

def suma(a,b):
    return a + b

def resta(a,b):
    return a - b

def division(a,b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: No se puede dividir por cero"

def multiplicacion(a,b):
    return a * b

if __name__ == "__main__":

    print("\nCalculadora")
    while True:
        op = menu()
        
        if op == '5':
            print("Saliendo del programa...")
            break
        
        if op in ['1', '2', '3', '4']:
            a = solicitar_numero("Primer número: ")
            b = solicitar_numero("Segundo número: ")
            if op == '1':
                print(f"La suma de {a} + {b} = {round(suma(a, b), 2)}")
            elif op == '2':
                print(f"La resta de {a} - {b} = {round(resta(a, b), 2)}")
            elif op == '3':
                print(f"La división de {a} / {b} = {division(a, b)}")
            elif op == '4':
                print(f"La multiplicación de {a} x {b} = {round(multiplicacion(a, b), 2)}")
        else:
            print("Opción incorrecta \n")