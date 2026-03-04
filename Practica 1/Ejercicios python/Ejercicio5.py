#Implemente la función list_add(mylist, e) para que añada el elemento e
#a la lista mylist y devuelva la lista resultante. Por ejemplo, la invocación
#de list_add([5, 2], 4) deberá devolver como resultado [5, 2, 4]. Si el
#elemento es nulo (‘None’), se deberá generar la excepción
#correspondiente.

def list_add(mylist, e):
    if e is None:
        raise ValueError("El elemento a añadir no puede ser None.")
    mylist.append(e)
    return mylist

try:
    print(list_add([5, 2], 4)) 
except ValueError as e:
    print(f"Error detectado: {e}")
