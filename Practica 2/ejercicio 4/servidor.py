import socket

socket_servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) #server udp

PORT = 65432
HOST = 'localhost'

socket_servidor.bind((HOST,PORT))
print("Server on")

mensaje, direccion_cliente = socket_servidor.recvfrom(1024)
print(mensaje.decode("UTF-8")) #imprimo mensaje del cliente (primera conexion)

mensaje = "Cual es tu nombre?".encode("UTF-8")
socket_servidor.sendto(mensaje,direccion_cliente) #pregunto su nombre

nombre,_= socket_servidor.recvfrom(1024)
print("La respuesta del cliente es:",nombre.decode("UTF-8")) #recivo el nombre


mensaje = (nombre.decode("utf-8") + ", que quieres para comer?")
print(mensaje)
socket_servidor.sendto((mensaje.encode("utf-8")),direccion_cliente)#pregunto que quiere para comer

respuesta,_= socket_servidor.recvfrom(1024)
print(nombre.decode("utf-8"),"quiere para comer:",respuesta.decode("UTF-8"))#imprimo lo que quiere

