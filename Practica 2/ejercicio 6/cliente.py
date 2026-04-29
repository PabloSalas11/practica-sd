import socket

PORT = 65432
HOST = 'localhost'

def iniciar_cliente():
    socket_cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        socket_cliente.connect((HOST, PORT))
        print("Conectado al servidor de archivos.")
        
        while True:
            prompt = input("\n> ").strip()
            if not prompt: continue
            
            socket_cliente.sendall(prompt.encode("UTF-8"))
            
            # Recibimos respuesta
            respuesta = socket_cliente.recv(4096).decode("UTF-8")
            print(respuesta)
            
            if prompt.upper() == "EXIT":
                break
                
    except Exception as e:
        print(f"Error de conexión: {e}")
    finally:
        socket_cliente.close()
        print("Conexión finalizada.")

if __name__ == "__main__":
    iniciar_cliente()