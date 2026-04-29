import socket
import os
import sys

PORT = 65432
HOST = 'localhost'

def ls_files():
    # Listamos el directorio de trabajo actual (dinámico)
    return os.listdir(os.getcwd())

def rm_file(archivo):
    if os.path.exists(archivo):
        os.remove(archivo)
        return True
    return False

def write_file(archivo, contenido):
    # Eliminamos la restricción de que el archivo deba existir
    with open(archivo, 'w') as f:
        f.write(contenido)
    return True

def cd_file(directorio):
    if os.path.isdir(directorio):
        os.chdir(directorio) # Cambiamos el directorio real del proceso
        return True
    return False
    
def mv_file(origen, destino):
    if os.path.exists(origen):
        os.rename(origen, destino)
        return True
    return False
    
def iniciar_servidor():
    socket_servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket_servidor.bind((HOST, PORT))
    socket_servidor.listen(1)
    print(f"Servidor iniciado. Directorio inicial: {os.getcwd()}")

    while True:
        conn, addr = socket_servidor.accept()
        print(f"Cliente conectado: {addr}")
        
        try:
            while True: # BUCLE DE SESIÓN: Mantiene al cliente conectado
                datos = conn.recv(1024)
                if not datos: break
                
                comando_raw = datos.decode("UTF-8").strip()
                if not comando_raw: continue
                
                print(f"Comando recibido: {comando_raw}")
                
                # Lógica de comandos
                if comando_raw.upper() == "EXIT":
                    conn.sendall(b"Desconectando...")
                    break # Sale del bucle del cliente, NO apaga el servidor
                
                elif comando_raw == "LS":
                    archivos = ls_files()
                    conn.sendall(f"Archivos: {', '.join(archivos)}".encode("UTF-8"))
                
                elif comando_raw.startswith("RM "):
                    archivo = comando_raw[3:].strip()
                    res = rm_file(archivo)
                    conn.sendall(b"OK" if res else b"ERROR: No encontrado")
                
                elif comando_raw.startswith("WRITE "):
                    parts = comando_raw.split(" ", 2)
                    if len(parts) >= 3:
                        write_file(parts[1], parts[2])
                        conn.sendall(b"Archivo escrito")
                    else:
                        conn.sendall(b"ERROR: Formato WRITE <file> <content>")
                
                elif comando_raw.startswith("CD "):
                    dir_dest = comando_raw[3:].strip()
                    res = cd_file(dir_dest)
                    conn.sendall(f"Directorio actual: {os.getcwd()}".encode("UTF-8") if res else b"ERROR: Directorio no existe")
                
                elif comando_raw.startswith("MV "):
                    parts = comando_raw.split(" ", 2)
                    if len(parts) == 3:
                        res = mv_file(parts[1], parts[2])
                        conn.sendall(b"Movido OK" if res else b"ERROR: Origen no existe")
                    else:
                        conn.sendall(b"ERROR: Formato MV <orig> <dest>")
                else:
                    conn.sendall(b"Comando no reconocido")
                    
        except Exception as e:
            print(f"Error con cliente {addr}: {e}")
        finally:
            print(f"Cerrando sesión de {addr}")
            conn.close() # Ahora sí cerramos, pero fuera del bucle de comandos

if __name__ == "__main__":
    iniciar_servidor()