# Implemente una función copiar(origen,destino) que copie el contenido
# del cheroorigen, en el cherodestino (usando open()).

def copiar(origen, destino):
    try:
        with open(origen, 'r') as f_origen:
            contenido = f_origen.read()
        
        with open(destino, 'w') as f_destino:
            f_destino.write(contenido)
        
        print(f"Archivo '{origen}' copiado exitosamente a '{destino}'.")
    
    except FileNotFoundError:
        print(f"Error: El archivo '{origen}' no existe.")
    except IOError as e:
        print(f"Error de E/S: {e}")

copiar('archivo_origen.txt', 'archivo_destino.txt')