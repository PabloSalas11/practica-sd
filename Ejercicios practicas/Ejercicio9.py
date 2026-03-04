#Implemente la función get_file_info(filename) para que devuelva una
#tupla con el tamaño en bytes del chero, cuyo nombre se indica como
#parámetro filename, en la primera posición, y una lista con las palabras
#acabadas con el carácter 's' que contenga el chero, en segunda posición.
#Por ejemplo, la invocación get_file_info('mifichero.txt'), suponiendo
#que 'mifichero.txt' contiene el texto “`La casa está pintada en muchos
#colores'', devolverá la tupla (39, ['muchos', 'colores']). Si el
#parámetro filename no es una cadena o es nulo (None) o si el chero
#indicado no existe, se deberá generar la excepción correspondiente.

def get_file_info(filename):
    # 1. Validamos que el parámetro sea una cadena (string)
    if not isinstance(filename, str):
        raise TypeError("El parámetro 'filename' debe ser una cadena de texto.")
    
    # 2. Validamos que no sea None
    if filename is None:
        raise ValueError("El parámetro 'filename' no puede ser nulo ('None').")
    
    # 3. Verificamos si el archivo existe
    if not os.path.exists(filename):
        raise FileNotFoundError(f"El archivo '{filename}' no existe.")
    
    # 4. Obtenemos el tamaño en bytes
    tamano_bytes = os.path.getsize(filename)
    
    # 5. Leemos el contenido del archivo
    with open(filename, 'r', encoding='utf-8') as f:
        contenido = f.read()
    
    # 6. Dividimos el contenido en palabras
    # Usamos split() que divide por espacios en blanco (incluye saltos de línea)
    palabras = contenido.split()
    
    # 7. Filtramos las palabras que terminan en 's' (ignorando mayúsculas/minúsculas)
    palabras_con_s = [palabra for palabra in palabras if palabra.lower().endswith('s')]
    
    # 8. Devolvemos la tupla resultante
    return (tamano_bytes, palabras_con_s)

# --- Ejemplos de uso ---
try:
    # Creamos un archivo de prueba para el ejemplo
    with open("mifichero.txt", "w") as f:
        f.write("La casa está pintada en muchos colores")
    
    print(f"Resultado: {get_file_info('mifichero.txt')}") 
    # Debería mostrar: (39, ['muchos', 'colores'])
    
    # Esto provocará una excepción:
    # print(get_file_info(None))
    
except (TypeError, ValueError, FileNotFoundError) as error:
    print(f"Excepción capturada: {error}")