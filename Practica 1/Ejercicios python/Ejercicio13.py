# Imprima por pantalla el listado de directorios de inicio de los usuarios
# que hay en el sistema (p. ej., /home/root , /home/osboxes, . . . ). Pista: hay
# un fichero con esta información. También existe una función muy
# interesante en Python llamada split, que convierte de string a lista.

import os   

try:
    with open('C:\\Windows\\System32\\config\\SAM', 'r') as f:
        for linea in f:
            partes = linea.split(':')
            if len(partes) > 5:  
                directorio_inicio = partes[5]
                print(directorio_inicio)
except FileNotFoundError:
    print("Error: El archivo 'C:\\Windows\\System32\\config\\SAM' no se encontró.")
except Exception as e:
    print(f"Error detectado: {e}")