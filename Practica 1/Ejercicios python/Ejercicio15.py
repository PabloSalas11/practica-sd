# Realice un script en Python que mueva al directorio actual, todos los
# archivos contenidos en subdirectorios del mismo. Tenga en cuenta que un
# directorio puede contener a su vez otros directorios y que la longitud en
# la jerarquía del árbol no está definida y por tanto, el script debe funcionar
# # para todos los casos.

import os
import shutil   

def mover_archivos_a_directorio_actual(directorio):
    for ruta, subdirs, archivos in os.walk(directorio):
        for archivo in archivos:
            ruta_completa = os.path.join(ruta, archivo)
            destino = os.path.join(directorio, archivo)
            shutil.move(ruta_completa, destino)
            print(f"Archivo '{archivo}' movido a '{directorio}'")

try:
    mover_archivos_a_directorio_actual(".") 
except Exception as e:
    print(f"Error detectado: {e}")
