# Python Program to Get the File Name From the File Path
import os

# file name with extension
file_name = os.path.basename('Practica 1\Ejercicios python\Ejercicio 1\Ejemplos de archivos-20260225\data_file.txt')

# file name without extension
print(os.path.splitext(file_name)[0])