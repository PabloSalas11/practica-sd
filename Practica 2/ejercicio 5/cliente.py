import socket

PORT = 65432
HOST = 'localhost'

def iniciar_cliente():
    socket_cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        socket_cliente.connect((HOST, PORT))
        
        nombre = input("Nombre del archivo: ").strip()
        socket_cliente.sendall(nombre.encode("UTF-8"))

        respuesta = socket_cliente.recv(1024).decode("UTF-8").strip()

        if respuesta == "EXISTE":
            opcion = input("Archivo encontrado. ¿Descargar? (SI/NO): ").strip().upper()
            socket_cliente.sendall(opcion.encode("UTF-8"))
            
            if opcion == "SI":
                nombre_local = "recibido_" + nombre
                with open(nombre_local, 'wb') as f: 
                    while True:
                        datos = socket_cliente.recv(1024) 
                        if not datos: # Si no hay más datos, el servidor cerró la conexión
                            break
                        f.write(datos)
                print(f"¡Descarga completa! Guardado como: {nombre_local}")
        else:
            print("El servidor no tiene ese archivo.")
    finally:
        socket_cliente.close()

if __name__ == "__main__":
    iniciar_cliente()