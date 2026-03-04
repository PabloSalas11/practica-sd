#Implemente la función list_add(mylist, e) para que añada el elemento e
#a la lista mylist y devuelva la lista resultante. Por ejemplo, la invocación
#de list_add([5, 2], 4) deberá devolver como resultado [5, 2, 4]. Si el
#elemento es nulo (‘None’), se deberá generar la excepción
#correspondiente.

def list_add(mylist, e):
    # 1. Validamos si el elemento es nulo
    if e is None:
        # Generamos una excepción de valor (ValueError) o una genérica
        raise ValueError("Error: No se permite añadir elementos nulos ('None') a la lista.")
    
    # 2. Añadimos el elemento al final de la lista
    mylist.append(e)
    
    # 3. Devolvemos la lista resultante
    return mylist

# --- Ejemplos de uso ---
try:
    print(f"Resultado exitoso: {list_add([5, 2], 4)}") # Debería mostrar [5, 2, 4]
    
    # Esto provocará la excepción:
    # print(list_add([1, 2], None)) 
    
except ValueError as error:
    print(f"Excepción capturada: {error}")