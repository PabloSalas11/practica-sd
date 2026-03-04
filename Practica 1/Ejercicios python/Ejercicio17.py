# Realizar un script en Python que combine todos los ficheros de texto
# (.txt) existentes en el directorio de trabajo actual en un único fichero de
# texto, llamado “union.txt”. Tanto los ficheros con una extensión distinta,
# como los que se encuentren en sub directorios, deberán ignorarse.

import os
def combinar_ficheros_txt():
    directorio_actual = os.getcwd()
    cheros_txt = [f for f in os.listdir(directorio_actual) if f.endswith('.txt')]
    
    with open('union.txt', 'w') as union:
        for fichero in cheros_txt:
            with open(fichero, 'r') as f:
                contenido = f.read()
                union.write(contenido + '\n')  

combinar_ficheros_txt()