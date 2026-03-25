import socket

socket_cliente=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

PORT = 65432
HOST = 'localhost'

server=(HOST,PORT)
mensaje="cliente on".encode("UTF-8")

socket_cliente.sendto(mensaje,server) #mando el primer mensaje de conexion

mensaje,_= socket_cliente.recvfrom(1024) #recivo la pregunta del servidor
print(mensaje.decode("UTF-8"))

envio=input().encode("UTF-8") 
socket_cliente.sendto(envio,server) # le mando la respuesta al server

mensaje,_= socket_cliente.recvfrom(1024) #recivo la pregunta del servidor
print(mensaje.decode("UTF-8"))

envio=input().encode("UTF-8") 
socket_cliente.sendto(envio,server) # le mando la respuesta al server

