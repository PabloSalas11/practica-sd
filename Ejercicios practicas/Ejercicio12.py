#Implemente una función copiar(origen,destino) que copie el contenido
#del cheroorigen, en el cherodestino (usando open()).

def copiar(origen, destino):
    """
    Copia el contenido del archivo origen al archivo destino.
    
    Args:
        origen: El nombre del archivo de origen.
        destino: El nombre del archivo de destino.
    """
    try:
        # Abrimos el archivo de origen en modo lectura ('r')
        with open(origen, 'r', encoding='utf-8') as archivo_origen:
            # Abrimos el archivo de destino en modo escritura ('w')
            # Si el archivo no existe, se crea. Si existe, se sobrescribe.
            with open(destino, 'w', encoding='utf-8') as archivo_destino:
                # Leemos todo el contenido del archivo origen
                contenido = archivo_origen.read()
                # Escribimos el contenido en el archivo destino
                archivo_destino.write(contenido)
        
        print(f"Contenido copiado exitosamente de '{origen}' a '{destino}'.")
        
    except FileNotFoundError:
        print(f"Error: El archivo de origen '{origen}' no existe.")
    except Exception as e:
        print(f"Ocurrió un error al copiar el archivo: {e}")

# --- Ejemplos de uso ---
# 1. Crear un archivo de prueba
with open("origen.txt", "w") as f:
    f.write("Este es el contenido del archivo original.\n")
    f.write("Será copiado al archivo destino.")

# 2. Copiar el archivo
copiar("origen.txt", "destino.txt")

# 3. Verificar el contenido del archivo destino
print("\nContenido del archivo destino:")
with open("destino.txt", "r") as f:
    print(f.read())