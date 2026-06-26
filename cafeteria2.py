# 1. Definimos nuestro inventario inicial
inventario = {
    "Mollete": 25.00,
    "Refresco": 18.50,
    "Papas": 15.00,
    "Torta": 35.00,
    "Café": 20.00
}

def registrar_venta():
    print("--- 🛒 Sistema de Ventas: Cafetería ---")
    
    # Mostramos el menú disponible usando .keys() e iteración
    print("Productos disponibles:")
    for producto in inventario.keys():
        print(f"- {producto} (${inventario[producto]})")
    print("-" * 35)

    # 2. Entrada de datos del usuario
    nombre_art = input("¿Qué producto desea comprar? ").capitalize().strip()
    
    # 3. Validación y lógica (Reto Extra)
    # Usamos .get() para evitar que el programa truene si la llave no existe
    precio = inventario.get(nombre_art)

    if precio is not None:
        try:
            cantidad = int(input(f"¿Cuántos '{nombre_art}' lleva? "))
            
            if cantidad > 0:
                total = precio * cantidad
                print("\n========================")
                print("     TICKET DE VENTA    ")
                print("========================")
                print(f"Producto: {nombre_art}")
                print(f"Cantidad: {cantidad}") 
                print(f"Precio: ${precio:.2f}")
                print("-" * 30)      
                print(f"Total a pagar: ${total:.2f}")
            else:
                print("⚠️ La cantidad debe ser mayor a cero.")
        except ValueError:
            print("❌ Error: Por favor ingresa un número válido para la cantidad.")
    else:
        # Alerta amigable si el producto no está en el diccionario
        print(f"⚠️ Lo sentimos, el producto '{nombre_art}' no se encuentra en el inventario.")

# Ejecutar el programa
registrar_venta()