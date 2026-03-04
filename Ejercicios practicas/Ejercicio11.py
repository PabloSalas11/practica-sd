#Implemente una función en Python que realice la unión de dos listas.
#Tenga encuenta quenopuedehaberelementosrepetidos.

def union_listas(lista1, lista2):
    """
    Calcula la unión de dos listas sin elementos repetidos.
    
    Args:
        lista1: La primera lista.
        lista2: La segunda lista.
        
    Returns:
        Una nueva lista que contiene todos los elementos únicos de ambas listas.
    """
    # Convertimos ambas listas a conjuntos (sets) para eliminar duplicados
    # y facilitar la operación de unión.
    set1 = set(lista1)
    set2 = set(lista2)
    
    # Realizamos la unión de los conjuntos
    union_set = set1.union(set2)
    
    # Convertimos el conjunto resultante de nuevo a una lista
    resultado = list(union_set)
    
    return resultado

# --- Ejemplos de uso ---
lista_a = [1, 2, 3, 4, 5, 5, 5]
lista_b = [4, 5, 6, 7, 8, 8]

resultado = union_listas(lista_a, lista_b)
print(f"Lista A: {lista_a}")
print(f"Lista B: {lista_b}")
print(f"Unión: {resultado}")  # Salida esperada: [1, 2, 3, 4, 5, 6, 7, 8] (el orden puede variar)

# Otro ejemplo
lista_c = ['manzana', 'banana', 'cereza', 'manzana']
lista_d = ['banana', 'uva', 'pera', 'banana']

resultado2 = union_listas(lista_c, lista_d)
print(f"\nLista C: {lista_c}")
print(f"Lista D: {lista_d}")
print(f"Unión: {resultado2}")  # Salida esperada: ['manzana', 'banana', 'cereza', 'uva', 'pera'] (el orden puede variar)