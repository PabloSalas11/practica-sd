#Realice un script en Python que mueva al directorio actual, todos los
#archivos contenidos en subdirectorios del mismo. Tenga en cuenta que un
#directorio puede contener a su vez otros directorios y que la longitud en
#la jerarquía del árbol no está de nida y por tanto, el script debe funcionar
#para todos los casos.

import os
import shutil

def mover_archivos_al_directorio_actual(directorio_raiz='.'):
    """
    Mueve todos los archivos de los subdirectorios al directorio actual.
    
    Args:
        directorio_raiz: El directorio desde donde comenzar a buscar (por defecto el actual).
    """
    print(f"Buscando archivos en subdirectorios de '{os.path.abspath(directorio_raiz)}'...")
    
    # os.walk recorre el directorio y todos sus subdirectorios
    for ruta_actual, directorios, archivos in os.walk(directorio_raiz):
        # Nos aseguramos de no procesar el directorio raíz como un subdirectorio
        if ruta_actual == directorio_raiz:
            continue
            
        for nombre_archivo in archivos:
            # Construimos la ruta completa del archivo
            ruta_completa_origen = os.path.join(ruta_actual, nombre_archivo)
            ruta_completa_destino = os.path.join(directorio_raiz, nombre_archivo)
            
            try:
                # Verificamos si ya existe un archivo con el mismo nombre en el directorio actual
                if os.path.exists(ruta_completa_destino):
                    print(f"Saltando '{nombre_archivo}': Ya existe en el directorio actual")
                    continue
                
                # Movemos el archivo
                shutil.move(ruta_completa_origen, ruta_completa_destino)
                print(f"Movido: '{nombre_archivo}' de '{ruta_actual}' a '{directorio_raiz}'")
                
            except Exception as e:
                print(f"Error al mover '{nombre_archivo}': {e}")

# --- Ejecución ---
movimiento_exitoso = mover_archivos_al_directorio_actual()

if movimiento_exitoso:
    print("\nProceso completado exitosamente.")
else:
    print("\nEl proceso finalizó con algunos errores.")