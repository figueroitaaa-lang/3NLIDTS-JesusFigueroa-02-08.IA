import tkinter as tk
from tkinter import messagebox

def mensaje():
    nombre = tbNombre.get()
    messagebox.showinfo("NOMBRE DE USUARIO", "BIENVENIDO :" + nombre)

def salir():
    apellido = tbApellido.get()
    messagebox.showinfo("HASTA PRONTO", "HASTA PRONTO :" + apellido)
    ventana.destroy()

ventana = tk.Tk()
ventana.title("Actividad 02 - Ventana en Blanco")
ventana.geometry("350x220")
ventana.configure(bg="green")

# Etiquetas y campos
lbNombre = tk.Label(text="Nombre :")
lbNombre.place(x=50, y=50)
tbNombre = tk.Entry()
tbNombre.place(x=110, y=50)

lbApellido = tk.Label(text="Apellido :")
lbApellido.place(x=50, y=90)
tbApellido = tk.Entry()
tbApellido.place(x=110, y=90)

# Botones
btnAceptar = tk.Button(ventana, text="Aceptar", command=mensaje)
btnAceptar.place(x=50, y=130)

btnCancelar = tk.Button(ventana, text="Cancelar", command=salir)
btnCancelar.place(x=150, y=130)

ventana.mainloop()
