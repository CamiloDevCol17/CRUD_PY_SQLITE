from tkinter import *
from tkinter import ttk, messagebox
import database

# ASEGURAR QUE LA TABLA EXISTA AL INICIAR EL PROGRAMA
#database.crear_tabla()

# VENTANA
root = Tk()
root.title("Gestión de Empleados")
root.geometry("900x500")

# VARIABLES
id_var = StringVar()
apellido_var = StringVar()
nombre_var = StringVar()
direccion_var = StringVar()
email_var = StringVar()

# FUNCIONES
def mostrar_datos():
    # Limpiar tabla visualmente
    tabla.delete(*tabla.get_children())
    # Cargar datos desde la DB
    for fila in database.listar_empleados():
        tabla.insert("", END, values=fila)

def agregar():
    if id_var.get() == "":
        messagebox.showwarning("Advertencia", "El ID es obligatorio")
        return
    try:
        database.agregar_empleado(
            int(id_var.get()),
            apellido_var.get(),
            nombre_var.get(),
            direccion_var.get(),
            email_var.get()
        )
        mostrar_datos()
        limpiar()
        messagebox.showinfo("Éxito", "Empleado agregado correctamente")
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo agregar: {e}")

def actualizar():
    seleccionado = tabla.focus()
    if not seleccionado:
        messagebox.showwarning("Advertencia", "Selecciona un empleado de la tabla")
        return

    try:
        # El ID no se cambia en el UPDATE (es la llave primaria)
        id_actual = id_var.get() 
        database.actualizar_empleado(
            apellido_var.get(),
            nombre_var.get(),
            direccion_var.get(),
            email_var.get(),
            id_actual
        )
        mostrar_datos()
        limpiar()
        messagebox.showinfo("Éxito", "Empleado actualizado")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def eliminar():
    seleccionado = tabla.focus()
    if not seleccionado:
        messagebox.showwarning("Advertencia", "Selecciona un empleado")
        return

    valores = tabla.item(seleccionado, "values")
    idempleado = valores[0]

    confirmar = messagebox.askyesno("Confirmar", "¿Deseas eliminar este registro?")
    if confirmar:
        database.eliminar_empleado(idempleado)
        mostrar_datos()
        limpiar()

def seleccionar(event):
    seleccionado = tabla.focus()
    valores = tabla.item(seleccionado, "values")
    if valores:
        id_var.set(valores[0])
        apellido_var.set(valores[1])
        nombre_var.set(valores[2])
        direccion_var.set(valores[3])
        email_var.set(valores[4])

def limpiar():
    id_var.set("")
    apellido_var.set("")
    nombre_var.set("")
    direccion_var.set("")
    email_var.set("")

# FORMULARIO
Label(root, text="ID").place(x=20, y=20)
Entry(root, textvariable=id_var).place(x=120, y=20)

Label(root, text="Apellido").place(x=20, y=60)
Entry(root, textvariable=apellido_var).place(x=120, y=60)

Label(root, text="Nombre").place(x=20, y=100)
Entry(root, textvariable=nombre_var).place(x=120, y=100)

Label(root, text="Dirección").place(x=20, y=140)
Entry(root, textvariable=direccion_var).place(x=120, y=140)

Label(root, text="Email").place(x=20, y=180)
Entry(root, textvariable=email_var).place(x=120, y=180)

# BOTONES
Button(root, text="Agregar", width=15, bg="green", fg="white", command=agregar).place(x=20, y=240)
Button(root, text="Actualizar", width=15, bg="blue", fg="white", command=actualizar).place(x=160, y=240)
Button(root, text="Eliminar", width=15, bg="red", fg="white", command=eliminar).place(x=300, y=240)
Button(root, text="Limpiar", width=15, command=limpiar).place(x=440, y=240)

# TABLA
tabla = ttk.Treeview(root, columns=("ID", "Apellido", "Nombre", "Dirección", "Email"), show="headings")
tabla.heading("ID", text="ID")
tabla.heading("Apellido", text="Apellido")
tabla.heading("Nombre", text="Nombre")
tabla.heading("Dirección", text="Dirección")
tabla.heading("Email", text="Email")

# Ajustar ancho de columnas
tabla.column("ID", width=50)
tabla.column("Email", width=200)

tabla.place(x=20, y=300, width=850, height=150)
tabla.bind("<ButtonRelease-1>", seleccionar)

# MOSTRAR DATOS AL INICIAR
mostrar_datos()

root.mainloop()