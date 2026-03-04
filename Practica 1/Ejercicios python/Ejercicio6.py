#Implemente la función list_del(mylist, e) para que elimine la primera
#ocurrencia del elemento e de la lista mylist y devuelva la lista resultante.
#Por ejemplo, la invocación list_del([5, 2, 4], 2) deberá devolver como
#resultado [5, 4]. Si el elemento es nulo (‘None’) o la lista mylist está
#vacía, se deberá generar la o las excepciones correspondientes.

def list_del(mylist, e, a):
    if e is None or a is None:
        raise ValueError("Los elementos a eliminar no pueden ser None.")
    if not mylist:
        raise ValueError("La lista no puede estar vacía.")
    
    try:
        mylist.remove(e)
        mylist.remove(a)
    except ValueError:
        print(f"El elemento {e} no se encuentra en la lista.")
        print(f"El elemento {a} no se encuentra en la lista.")
    
    return mylist

try:
    print(list_del([5, 2, 4, 2], 2, 4))
except ValueError as error:
    print(f"Error detectado: {error}")