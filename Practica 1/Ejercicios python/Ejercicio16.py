# Realizar un script en Python que imprima por pantalla el directorio de
# trabajo actual, junto a la lista de cheros existentes en dicho directorio.
# Posteriormente, el mismo script permitirá al usuario renombrar un
# chero. Para ello solicitará al usuario el nombre del chero que quiere
# renombrar y el nuevo nombre que quiere darle. Se deben gestionar
# correctamente las posibles excepciones que puedan darse en la ejecución
# del script.

import os

def listar_directorio_y_renombrar(): 
    try:
        directorio_actual = os.getcwd()
        print(f"Directorio de trabajo actual: {directorio_actual}")
        
        cheros = os.listdir(directorio_actual)
        print("Cheros existentes en el directorio:")
        for chero in cheros:
            print(f"- {chero}")
        
        nombre_viejo = input("Ingrese el nombre del chero que desea renombrar: ")
        nombre_nuevo = input("Ingrese el nuevo nombre para el chero: ")
        
        ruta_vieja = os.path.join(directorio_actual, nombre_viejo)
        ruta_nueva = os.path.join(directorio_actual, nombre_nuevo)
        
        os.rename(ruta_vieja, ruta_nueva)
        print(f"Chero '{nombre_viejo}' renombrado a '{nombre_nuevo}' exitosamente.")
    
    except FileNotFoundError:
        print("Error: El chero especificado no se encontró.")
    except FileExistsError:
        print("Error: Ya existe un chero con el nuevo nombre.")
    except Exception as e:
        print(f"Error detectado: {e}")

listar_directorio_y_renombrar()