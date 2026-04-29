import socket
import os

PORT = 65432
HOST = 'localhost'

CARPETA_BASE = r"C:\Users\pablo\OneDrive\Escritorio\practica sd\Practica 2\ejercicio 5"

def enviar_archivo(conexion, ruta):
    # Abrir en binario 
    with open(ruta, 'rb') as f:
        datos = f.read(1024)
        while datos:
            conexion.sendall(datos) # Enviamos bloque a bloque
            datos = f.read(1024)

def iniciar_servidor():
    socket_servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket_servidor.bind((HOST, PORT))
    socket_servidor.listen(1)
    print(f"Servidor activo en: {CARPETA_BASE}")

    while True:
        conn, addr = socket_servidor.accept()
        try:
            # Recibir nombre 
            nombre = conn.recv(1024).decode("UTF-8").strip()
            ruta_final = os.path.join(CARPETA_BASE, nombre)

            if os.path.isfile(ruta_final): # Verificamos existencia
                conn.sendall(b"EXISTE")
                
                # Esperar el SI del cliente
                confirmacion = conn.recv(1024).decode("UTF-8").strip().upper()
                if confirmacion == "SI":
                    print(f"Enviando: {nombre}")
                    enviar_archivo(conn, ruta_final)
            else:
                conn.sendall(b"ERROR")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            conn.close() # Cerramos 

if __name__ == "__main__":
    iniciar_servidor()