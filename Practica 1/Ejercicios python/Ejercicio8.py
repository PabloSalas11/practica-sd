#Implemente la función prime(a, b) para que devuelva una lista con los
#números primos en el intervalo cerrado [a, b]. Por ejemplo, la invocación
#prime(2, 10) deberá devolver como resultado [2, 3, 5, 7]. Si los
#parámetros a o b no son enterososonnulos(None), se deberá generar la o
#las excepciones correspondientes.

def es_primo(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime(a, b):
    if a is None or b is None:
        raise ValueError("Los parámetros a y b no pueden ser None.")
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Los parámetros a y b deben ser enteros.")
    
    primos = [n for n in range(a, b + 1) if es_primo(n)]
    return primos


print(f"Números primos entre 2 y 10: {prime(2, 10)}")
