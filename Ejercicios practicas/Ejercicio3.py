import shutil
import filecmp
import os

# Haga un script en Python que cree una copia de un chero cualquiera.
# Puede implementar una función propia o utilizar una existente. A
# continuación, utilice la librería/módulo necesario para comprobar que los
# cheros anteriores son iguales.


def gestionar_copia(nombre_origen, nombre_destino):
    # 1. Creamos un archivo de prueba para el ejemplo
    with open(nombre_origen, "w", encoding="utf-8") as f:
        f.write("Contenido de prueba para el sistema de ficheros.\n¡Funciona perfectamente!")

    try:
        # 2. Copiamos el fichero. 
        # 'copy2' es excelente porque preserva también los metadatos (fechas, etc.)
        shutil.copy2(nombre_origen, nombre_destino)
        print(f"✅ Fichero '{nombre_origen}' copiado a '{nombre_destino}'.")
        
        # 3. Comprobamos si son iguales usando la librería 'filecmp'
        # shallow=False obliga a comparar el contenido real bit a bit, no solo los metadatos
        son_iguales = filecmp.cmp(nombre_origen, nombre_destino, shallow=False)
        
        if son_iguales:
            print("✨ Verificación: Los archivos son idénticos.")
        else:
            print("⚠️ Verificación: Se han detectado diferencias.")
            
    except Exception as e:
        print(f"❌ Ha ocurrido un error: {e}")

# Ejecución
gestionar_copia("original.txt", "copia_verificada.txt")