import tkinter as tk
from tkinter import messagebox

def click_boton(valor):
    # Inserta el valor del botón presionado en la pantalla
    pantalla.insert(tk.END, valor)

def limpiar_pantalla():
    pantalla.delete(0, tk.END)

def calcular():
    try:
        # Evalúa la expresión matemática escrita en la pantalla
        resultado = eval(pantalla.get())
        limpiar_pantalla()
        pantalla.insert(tk.END, str(resultado))
    except ZeroDivisionError:
        messagebox.showerror("Error", "No se puede dividir por cero")
        limpiar_pantalla()
    except Exception:
        messagebox.showerror("Error", "Entrada no válida")
        limpiar_pantalla()

# Configuración de la ventana principal
ventana = tk.Tk()
ventana.title("Calculadora Pro")
ventana.geometry("300x400")
ventana.resizable(False, False)
ventana.configure(bg="#2c3e50")

# Pantalla de visualización
pantalla = tk.Entry(ventana, font=("Arial", 24), borderwidth=5, relief="flat", justify="right")
pantalla.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="nsew")

# Definición de botones (Texto, Fila, Columna)
botones = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

# Crear y colocar botones en la cuadrícula
for (texto, fila, columna) in botones:
    if texto == '=':
        comando = calcular
        color = "#27ae60" # Verde para el igual
    elif texto == 'C':
        comando = limpiar_pantalla
        color = "#e74c3c" # Rojo para limpiar
    else:
        comando = lambda t=texto: click_boton(t)
        color = "#34495e" # Gris oscuro para números

    tk.Button(ventana, text=texto, width=5, height=2, font=("Arial", 14, "bold"),
              bg=color, fg="white", relief="flat",
              command=comando).grid(row=fila, column=columna, padx=5, pady=5, sticky="nsew")

# Ajustar el peso de las columnas para que se expandan parejo
for i in range(4):
    ventana.grid_columnconfigure(i, weight=1)

ventana.mainloop()