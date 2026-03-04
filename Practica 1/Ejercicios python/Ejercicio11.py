# Implemente una función en Python que realice la unión de dos listas.
# Tenga encuenta quenopuedehaberelementosrepetidos.

def union(lista1, lista2):
    if not isinstance(lista1, list) or not isinstance(lista2, list):
        raise ValueError("Ambos parámetros deben ser listas.")
    
    set1 = set(lista1)
    set2 = set(lista2)
    
    resultado = list(set1.union(set2))
    
    return resultado

print(union([1, 2, 3], [3, 4, 5]))