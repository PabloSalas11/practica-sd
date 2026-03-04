#Implemente un script en Python, utilizando el módulo os, que liste todos
#los cherosdel directorio actual junto a su tamaño en bytes. Por último, el
#script mostrará la suma total del tamaño de los cheros del directorio. Se
#deben incluir, además, los cheros existentes en subdirectorios.

import os

def listar_archivos_con_tamano(directorio='.'):
    """
    Lista todos los archivos del directorio actual (y subdirectorios) 
    junto a su tamaño en bytes.
    
    Args:
        directorio: El directorio a escanear (por defecto el actual).
    """
    total_tamano = 0
    
    print(f"Archivos en '{os.path.abspath(directorio)}':\n")
    
    # os.walk recorre el directorio y todos sus subdirectorios
    for ruta_actual, directorios, archivos in os.walk(directorio):
        for nombre_archivo in archivos:
            # Construimos la ruta completa del archivo
            ruta_completa = os.path.join(ruta_actual, nombre_archivo)
            
            try:
                # Obtenemos el tamaño del archivo en bytes
                tamano = os.path.getsize(ruta_completa)
                total_tamano += tamano
                
                # Mostramos el nombre del archivo y su tamaño
                print(f"{nombre_archivo}: {tamano} bytes")
                
            except OSError as e:
                print(f"Error al obtener tamaño de {nombre_archivo}: {e}")
    
    print(f"\nSuma total del tamaño de los archivos: {total_tamano} bytes")

# --- Ejecución ---
listar_archivos_con_tamano()