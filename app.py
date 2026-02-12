def menu():
    print("\n\nMenú de opciones:")
    print("1. Sumar")
    print("2. Restar")
    print("3. Dividir")
    print("4. Salir")
    op = input("Seleccione una opción: ")
    return op

def suma(a,b):
    return a + b

def resta(a,b):
    return a - b

def division(a,b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: No se puede dividir por cero"
    

if __name__ == "__main__":

    print ("Calculadora")



    while True:
        op = menu()
        if op in ['1', '2', '3', '4']:
            if op == '4':
                print("Saliendo del programa...")
                break
            if op == '1':
                a = float(input("Primer número: "))
                b = float(input("Segundo número: "))
                print(f"La suma de {a} + {b} = {round(suma(a,b),2)}")
            if op == '2':
                a = float(input("Primer número: "))
                b = float(input("Segundo número: "))
                print(f"La resta de {a} - {b} = {round(resta(a,b),2)}")
            if op == '3':
                a = float(input("Dividendo: "))
                b = float(input("Divisor: "))
                print(f"La división de {a} / {b} = {division(a,b)}")
        else:
            print("Opción incorrecta \n")



