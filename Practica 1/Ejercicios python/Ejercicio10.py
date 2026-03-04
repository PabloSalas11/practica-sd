#Implemente una función en Python que realice la intersección de dos
#listas. Tenga en cuenta que no puede haber elementos repetidos.


def interseccion(lista1, lista2):
    if not isinstance(lista1, list) or not isinstance(lista2, list):
        raise ValueError("Ambos parámetros deben ser listas.")
    
    set1 = set(lista1)
    set2 = set(lista2)
    
    resultado = list(set1.intersection(set2))
    
    return resultado

print(interseccion([1, 2, 3], [3, 4, 5]))