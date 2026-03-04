#Existe una variable de entorno que nos permite ejecutar comandos
#ubicados en /bin, sin necesidad de escribir la ruta completa, ni situarnos
#en el directorio en cuestión, muestra en pantalla el valor que contiene.
#¿Qué módulopermite ver esto usando import nombreDelModulo al principio
#del script?

import os
variable = os.environ.get('PATH')
print(variable)