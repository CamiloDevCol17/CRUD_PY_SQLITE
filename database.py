import sqlite3

# Asegúrate de que esta ruta sea la misma donde guardaste el archivo con DB Browser
DB_PATH = r"C:\Users\camil\j.db" 

def conectar():
    # El timeout ayuda a evitar el error "database is locked"
    return sqlite3.connect(DB_PATH, timeout=20)

def listar_empleados():
    conn = conectar()
    cursor = conn.cursor()
    # Usamos el nombre exacto de la tabla
    cursor.execute("SELECT * FROM empleados")
    datos = cursor.fetchall()
    conn.close()
    return datos

def agregar_empleado(idEmpleado, apellido, nombre, direccion, email):
    conn = conectar()
    cursor = conn.cursor()
    # Ajustado a idEmpleado (con E mayúscula)
    cursor.execute("""
        INSERT INTO empleados (idEmpleado, apellido, nombre, direccion, email)
        VALUES (?, ?, ?, ?, ?)
    """, (idEmpleado, apellido, nombre, direccion, email))
    conn.commit()
    conn.close()

def actualizar_empleado(apellido, nombre, direccion, email, idEmpleado):
    conn = conectar()
    cursor = conn.cursor()
    # Ajustado a idEmpleado
    cursor.execute("""
        UPDATE empleados
        SET apellido=?, nombre=?, direccion=?, email=?
        WHERE idEmpleado=?
    """, (apellido, nombre, direccion, email, idEmpleado))
    conn.commit()
    conn.close()

def eliminar_empleado(idEmpleado):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM empleados WHERE idEmpleado=?", (idEmpleado,))
    conn.commit()
    conn.close()
    
def crear_tabla():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS empleados (
            idEmpleado INTEGER PRIMARY KEY,
            apellido TEXT,
            nombre TEXT,
            direccion TEXT,
            email TEXT
        )
    """)
    conn.commit()
    conn.close()