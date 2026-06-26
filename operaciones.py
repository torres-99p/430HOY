import math

while True:
    # Menú
    print("\n=== MENÚ DE OPERACIONES ===")
    print("1. Raiz cuadrada")
    print("2. Exponente")
    print("3. Operación AND")
    print("4. Operación OR")
    print("5. Salir")

    opcion = int(input("Selecciona una opción: "))

    # Raíz cuadrada
    if opcion == 1:
        numero = float(input("Ingresa un número: "))
        resultado = math.sqrt(numero)
        print("La raíz cuadrada es:", resultado)

    # Exponente
    elif opcion == 2:
        base = float(input("Ingresa la base: "))
        exponente = float(input("Ingresa el exponente: "))
        resultado = base ** exponente
        print("El resultado es:", resultado)

    # Operación AND
    elif opcion == 3:
        valor1 = bool(int(input("Ingresa 1 para True o 0 para False: ")))
        valor2 = bool(int(input("Ingresa 1 para True o 0 para False: ")))
        resultado = valor1 and valor32
        print("Resultado AND:", resultado)

    # Operación OR
    elif opcion == 4:
        valor1 = bool(int(input("Ingresa 1 para True o 0 para False: ")))
        valor2 = bool(int(input("Ingresa 1 para True o 0 para False: ")))
        resultado = valor1 or valor2
        print("Resultado OR:", resultado)

    # Salir
    elif opcion == 5:
        print("Saliendo del programa...")
        break

    else:
        print("Opción no válida")