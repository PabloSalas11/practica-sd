#Imprima por pantalla el listado de directorios de inicio de los usuarios
#que hay en el sistema (p. ej., /home/root , /home/osboxes, . . . ). Pista: hay
#un chero con esta información. También existe una función muy
#interesante en Python llamada split, que convierte de string a lista.

import os

def listar_directorios_inicio():
    """
    Imprime el listado de directorios de inicio de los usuarios del sistema.
    Busca la información en el archivo /etc/passwd.
    """
    try:
        # Abrimos el archivo /etc/passwd en modo lectura
        with open('/etc/passwd', 'r') as f:
            # Leemos cada línea del archivo
            for linea in f:
                # Eliminamos el salto de línea al final
                linea = linea.strip()
                
                # Dividimos la línea por el carácter ':'
                # Esto nos da una lista con los campos del usuario
                campos = linea.split(':')
                
                # El directorio de inicio del usuario está en la 6ª posición (índice 5)
                # Formato: root:x:0:0:root:/root:/bin/bash
                if len(campos) >= 6:
                    directorio_inicio = campos[5]
                    print(directorio_inicio)
                    
    except FileNotFoundError:
        print("Error: No se encontró el archivo '/etc/passwd'.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")

# --- Ejecución ---
print("Directorios de inicio de los usuarios:")
listar_directorios_inicio()