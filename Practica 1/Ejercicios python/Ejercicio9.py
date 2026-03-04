#Implemente la función get_file_info(filename) para que devuelva una
#tupla con el tamaño en bytes del fichero, cuyo nombre se indica como
#parámetro filename, en la primera posición, y una lista con las palabras
#acabadas con el carácter 's' que contenga el fichero, en segunda posición.
#Por ejemplo, la invocación get_file_info('mifichero.txt'), suponiendo
#que 'mifichero.txt' contiene el texto “`La casa está pintada en muchos
#colores'', devolverá la tupla (39, ['muchos', 'colores']). Si el
#parámetro filename no es una cadena o es nulo (None) o si el fichero
#indicado no existe, se deberá generar la excepción correspondiente.

def get_file_info(filename):
    if filename is None:
        raise ValueError("El nombre del fichero no puede ser None.")
    if not isinstance(filename, str):
        raise TypeError("El nombre del fichero debe ser una cadena de texto.")
    
    try:
        with open(filename, 'r') as file:
            contenido = file.read()
            palabras = contenido.split()
            palabras_con_s = [palabra for palabra in palabras if palabra.endswith('s')]
            tamaño = len(contenido.encode('utf-8'))  # Tamaño en bytes
            return (tamaño, palabras_con_s)
    except FileNotFoundError:
        raise FileNotFoundError(f"El fichero '{filename}' no existe.")

get_file_info('mifichero.txt')   