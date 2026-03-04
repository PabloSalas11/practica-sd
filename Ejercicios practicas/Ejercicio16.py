#Realizar un script en Python que imprima por pantalla el directorio de
#trabajo actual, junto a la lista de cheros existentes en dicho directorio.
#Posteriormente, el mismo script permitirá al usuario renombrar un
#chero. Para ello solicitará al usuario el nombre del chero que quiere
#renombrar y el nuevo nombre que quiere darle. Se deben gestionar
#correctamente las posibles excepciones que puedan darse en la ejecución
#del script 

import os
import shutil

def renombrar_archivo():
    """
    Muestra el directorio actual y la lista de archivos, luego permite 
    renombrar un archivo, gestionando excepciones.
    """
    try:
        # 1. Obtener y mostrar el directorio actual
        directorio_actual = os.getcwd()
        print(f"Directorio actual: {directorio_actual}")
        
        # 2. Obtener y mostrar la lista de archivos
        archivos = os.listdir(directorio_actual)
        print("\nArchivos en el directorio:")
        for archivo in archivos:
            print(f"- {archivo}")
        
        # 3. Solicitar al usuario el nombre del archivo a renombrar
        nombre_original = input("\nIngrese el nombre del archivo que desea renombrar: ").strip()
        
        # Verificar si el archivo existe
        if not os.path.exists(nombre_original):
            print(f"Error: El archivo '{nombre_original}' no existe.")
            return
        
        # Verificar si es un archivo (y no un directorio)
        if not os.path.isfile(nombre_original):
            print(f"Error: '{nombre_original}' es un directorio, no un archivo.")
            return
        
        # 4. Solicitar el nuevo nombre
        nuevo_nombre = input("Ingrese el nuevo nombre para el archivo: ").strip()
        
        # Verificar si el nuevo nombre ya existe
        if os.path.exists(nuevo_nombre):
            print(f"Error: Ya existe un archivo con el nombre '{nuevo_nombre}'.")
            return
        
        # 5. Renombrar el archivo
        os.rename(nombre_original, nuevo_nombre)
        print(f"\nArchivo '{nombre_original}' renombrado exitosamente a '{nuevo_nombre}'.")
        
    except FileNotFoundError:
        print("Error: El archivo especificado no se encontró.")
    except PermissionError:
        print("Error: No tiene permisos para renombrar este archivo.")
    except OSError as e:
        print(f"Error del sistema operativo: {e}")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

# --- Ejecución ---
renombrar_archivo()