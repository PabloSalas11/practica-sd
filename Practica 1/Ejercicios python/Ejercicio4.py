#Implemente la función accum(x, y, z) para que devuelva la suma de
#aquellos parámetros que incluyan un número par. Por ejemplo, la
#invocación accum(5, 4, 2) deberá devolver como resultado 6. Si alguno
#de los tres argumentos x, y, o z no es un valor entero, se deberágenerar
#la excepción correspondiente.

def accum(x, y, z):
    parametros = [x, y, z]
    
    for p in parametros:
        if not isinstance(p, int):
            raise TypeError(f"El parámetro {p} no es un número entero.")
    
    resultado = sum(n for n in parametros if n % 2 == 0)
    
    return resultado

try:
    print(f"Resultado de accum(5, 4, 2): {accum(5, 4, 2)}") 
    print(f"Resultado de accum(10, 3, 8): {accum(10, 3, 8)}") 
except TypeError as e:
    print(f"Error detectado: {e}")