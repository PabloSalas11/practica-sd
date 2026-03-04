# Implemente un script en Python, utilizando el módulo os, que liste todos
# los ficheros del directorio actual junto a su tamaño en bytes. Por último, el
# script mostrará la suma total del tamaño de los ficheros del directorio. Se
# deben incluir, además, los ficheros existentes en subdirectorios.

import os

def listar_ficheros_y_tamanos(directorio):
    total_tamano = 0
    
    for ruta, subdirs, archivos in os.walk(directorio):
        for archivo in archivos:
            ruta_completa = os.path.join(ruta, archivo)
            tamano = os.path.getsize(ruta_completa)
            print(f"{ruta_completa}: {tamano} bytes")
            total_tamano += tamano
            
    print(f"Tamaño total de los ficheros: {total_tamano} bytes")


listar_ficheros_y_tamanos(".") 
