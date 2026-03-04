# Python Program to Get File Creation and Modification Date
import time
import pathlib
import os

file = pathlib.Path('Practica 1\Ejercicios python\Ejercicio 1\Ejemplos de archivos-20260225\data_file.txt')
print("Last modification time: %s" % time.ctime(os.path.getmtime(file)))
print("Last metadata change time or path creation time: %s" % time.ctime(os.path.getctime(file)))