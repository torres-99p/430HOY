def calcular_estatus():
    print("--- Sistema de Calificaciones Institucional ---")
    
    try:
        # 1. Entrada de datos y conversión a float
        p1 = float(input("Ingrese la calificación del Primer Parcial: "))
        p2 = float(input("Ingrese la calificación del Segundo Parcial: "))
        p3 = float(input("Ingrese la calificación del Tercer Parcial: "))

        # 2. Reto extra: Validación de rango (0 - 10)
        for nota in [p1, p2, p3]:
            if nota < 0 or nota > 10:
                print("Error: Las calificaciones deben estar entre 0 y 10.")
                return # Termina el programa

        # 3. Cálculo del promedio ponderado
        # Suponiendo pesos iguales (33.3% c/u), o simple:
        promedio = (p1 + p2 + p3) / 3

        print(f"\nPromedio final: {promedio:.2f}")

        # 4. Estructura if-elif-else para determinar estatus
        # (Ajustado a una normativa institucional estándar)
        if promedio >= 8.0:
            status = "Aprobado"
        elif promedio >= 6.0:
            status = "Acreditado con condiciones"
        else:
            status = "Reprobado"

        print(f"Resultado: {status}")

    except ValueError:
        print("Error: Por favor, ingrese solo valores numéricos.")

# Ejecutar el programa
calcular_estatus()