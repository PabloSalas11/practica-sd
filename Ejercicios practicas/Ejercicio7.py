# Implemente la función dict_add(mydict, t) para que añada la tupla
# (clave, valor) t pasada por parámetro al diccionario mydict. Por ejemplo,
# la invocación dict_add({1: 'manzana'}, (2, 'fresa')) deberá devolver
# como resultado {1: 'manzana', 2: 'fresa'}. Si el elemento t es nulo
# (None) o no es una tupla de dos elementos, se deberá generar la o las
# excepciones correspondientes.   

def dict_add(mydict, t):
    # 1. Validamos si el elemento es None
    if t is None:
        raise ValueError("Error: No se permite añadir elementos nulos ('None') al diccionario.")
    
    # 2. Validamos si t es una tupla de dos elementos
    if not isinstance(t, tuple) or len(t) != 2:
        raise ValueError("Error: El elemento debe ser una tupla de dos elementos (clave, valor).")
    
    # 3. Añadimos la tupla al diccionario
    clave, valor = t
    mydict[clave] = valor
    
    return mydict

# --- Ejemplos de uso ---
try:
    print(f"Resultado exitoso: {dict_add({1: 'manzana'}, (2, 'fresa'))}") # {1: 'manzana', 2: 'fresa'}
    
    # Esto provocará la excepción:
    # print(dict_add({1: 'manzana'}, None)) 
    # print(dict_add({1: 'manzana'}, (2, 'fresa', 3))) # No es una tupla de dos elementos
    
except ValueError as error:
    print(f"Excepción capturada: {error}")