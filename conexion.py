import mysql.connector

def conectar():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="1112_2026",
            database="proyecto_app"
        )

        print("Conexión exitosa con MySQL")
        return conexion

    except mysql.connector.Error as error:
        print("Error al conectar:", error)
        return None