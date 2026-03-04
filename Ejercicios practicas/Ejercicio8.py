#Implemente la función prime(a, b) para que devuelva una lista con los
#números primos en el intervalo cerrado [a, b]. Por ejemplo, la invocación
#prime(2, 10) deberá devolver como resultado [2, 3, 5, 7]. Si los
#parámetros a o b no son enterososonnulos(None), se deberá generar la o
#las excepciones correspondientes.

def es_primo(num):
    """Función auxiliar para verificar si un número es primo."""
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def prime(a, b):
    # 1. Validamos que ambos parámetros sean enteros
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Ambos parámetros (a y b) deben ser números enteros.")
    
    # 2. Validamos que no sean None (aunque el TypeError ya lo cubre, es buena práctica)
    if a is None or b is None:
        raise ValueError("Los parámetros no pueden ser nulos ('None').")
    
    # 3. Generamos la lista de primos en el rango [a, b]
    lista_primos = [num for num in range(a, b + 1) if es_primo(num)]
    
    return lista_primos

# --- Ejemplos de uso ---
try:
    print(f"Primos entre 2 y 10: {prime(2, 10)}") # [2, 3, 5, 7]
    print(f"Primos entre 10 y 20: {prime(10, 20)}") # [11, 13, 17, 19]
    
    # Esto provocará una excepción:
    # print(prime(2, None)) 
    
except (TypeError, ValueError) as error:
    print(f"Excepción capturada: {error}")