from conexion import conectar

bd = conectar()

if bd:
    bd.close()