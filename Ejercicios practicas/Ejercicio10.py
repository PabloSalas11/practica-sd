#Implemente una función en Python que realice la intersección de dos
#listas. Tenga en cuenta que no puede haber elementos repetidos.

def interseccion_listas(lista1, lista2):
    """
    Calcula la intersección de dos listas sin elementos repetidos.
    
    Args:
        lista1: La primera lista.
        lista2: La segunda lista.
        
    Returns:
        Una nueva lista que contiene solo los elementos comunes a ambas listas,
        sin duplicados.
    """
    # Convertimos ambas listas a conjuntos (sets) para eliminar duplicados
    # y facilitar la operación de intersección.
    set1 = set(lista1)
    set2 = set(lista2)
    
    # Realizamos la intersección de los conjuntos
    interseccion_set = set1.intersection(set2)
    
    # Convertimos el conjunto resultante de nuevo a una lista
    resultado = list(interseccion_set)
    
    return resultado

# --- Ejemplos de uso ---
lista_a = [1, 2, 3, 4, 5, 5, 5]
lista_b = [4, 5, 6, 7, 8, 8]

resultado = interseccion_listas(lista_a, lista_b)
print(f"Lista A: {lista_a}")
print(f"Lista B: {lista_b}")
print(f"Intersección: {resultado}")  # Salida esperada: [4, 5] (el orden puede variar)

# Otro ejemplo
lista_c = ['manzana', 'banana', 'cereza', 'manzana']
lista_d = ['banana', 'uva', 'pera', 'banana']

resultado2 = interseccion_listas(lista_c, lista_d)
print(f"\nLista C: {lista_c}")
print(f"Lista D: {lista_d}")
print(f"Intersección: {resultado2}")  # Salida esperada: ['banana']