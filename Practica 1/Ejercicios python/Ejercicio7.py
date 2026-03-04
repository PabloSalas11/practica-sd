#Implemente la función dict_add(mydict, t) para que añada la tupla
#(clave, valor) t pasada por parámetro al diccionario mydict. Por ejemplo,
#la invocación dict_add({1: 'manzana'}, (2, 'fresa')) deberá devolver
#como resultado {1: 'manzana', 2: 'fresa'}. Si el elemento t es nulo

def dict_add(mydict, t):
    if t is None:
        raise ValueError("La tupla a añadir no puede ser None.")
    if not isinstance(t, tuple) or len(t) != 2:
        raise ValueError("El elemento t debe ser una tupla de la forma (clave, valor).")
    
    clave, valor = t
    mydict[clave] = valor
    return mydict

try:
    print(dict_add({1: 'manzana'}, (2, 'fresa')))   
except ValueError as e:
    print(f"Error detectado: {e}")