def menu():
    print("Menú de opciones:")
    print("1. Sumar")
    print("2. Salir")
    op = input("Seleccione una opción: ")
    return op

def suma(a,b):
    return a + b

if __name__ == "__main__":

    print ("Calculadora")



    while True:
        op = menu()
        if op in ['1','2']:
            if op == '2':
                print("Saliendo del programa...")
                break
            if op == '1':
                a = float(input("Primer número: "))
                b = float(input("Segundo número: "))
                print(f"La suma de {a} + {b} = {round(suma(a,b),2)}")
        else:
            print("Opción incorrecta \n")



