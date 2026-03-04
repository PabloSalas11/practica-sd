#Implemente la función list_del(mylist, e) para que elimine la primera
#ocurrencia del elemento e de la lista mylist y devuelva la lista resultante.
#Por ejemplo, la invocación list_del([5, 2, 4], 2) deberá devolver como
#resultado [5, 4]. Si el elemento es nulo (‘None’) o la lista mylist está
#vacía, se deberá generar la o las excepciones correspondientes.

def list_del(mylist, e):
    # 1. Comprobamos si la lista está vacía
    if not mylist:
        raise ValueError("Operación inválida: La lista está vacía.")
    
    # 2. Comprobamos si el elemento es None
    if e is None:
        raise ValueError("Operación inválida: No se puede buscar un elemento 'None'.")
    
    # 3. Intentamos eliminar la primera ocurrencia
    # Usamos un bloque try-except por si el elemento no existe en la lista
    try:
        mylist.remove(e)
    except ValueError:
        # Re-lanzamos o manejamos el error si e no está en mylist
        raise ValueError(f"El elemento {e} no existe en la lista.")
    
    return mylist

# --- Ejemplos de ejecución ---
try:
    print(f"Resultado estándar: {list_del([5, 2, 4], 2)}") # [5, 4]
    
    # Casos que generarán excepciones:
    # print(list_del([], 5))       # Error: Lista vacía
    # print(list_del([1, 2], None)) # Error: Elemento None
    
except ValueError as err:
    print(f"⚠️ Error: {err}")