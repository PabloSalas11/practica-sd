#Haga un script en Python que cree una copia de un fichero cualquiera.
#Puede implementar una función propia o utilizar una existente. A
#continuación, utilice la librería/módulo necesario para comprobar que los
#ficheros anteriores son iguales.

import shutil
import filecmp
shutil.copyfile('fichero1.txt', 'fichero2.txt')
if filecmp.cmp('fichero1.txt', 'fichero2.txt'):
    print("Los ficheros son iguales")
else:
    print("Los ficheros son diferentes")
    
    
