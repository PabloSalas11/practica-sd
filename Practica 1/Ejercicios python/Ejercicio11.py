# Implemente una función en Python que realice la unión de dos listas.
# Tenga encuenta que no puede haber elementos repetidos.

def union(lista1, lista2, lista3):
    if not isinstance(lista1, list) or not isinstance(lista2, list) or not isinstance(lista3, list):
        raise ValueError("Todos los parámetros deben ser listas.")
    
    set1 = set(lista1)
    set2 = set(lista2)
    set3 = set(lista3)
    
    resultado = list(set1.union(set2).union(set3))
    
    return resultado

print(union([1, 2, 3], [3, 4, 5], [5, 6, 9]))