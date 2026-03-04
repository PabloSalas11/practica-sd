# Python Program Read a File Line by Line Into a List

with open("Practica 1\Ejercicios python\Ejercicio 1\Ejemplos de archivos-20260225\data_file.txt") as f:
    content_list = f.readlines()

# print the list
print(content_list)

# remove new line characters
content_list = [x.strip() for x in content_list]
print(content_list)