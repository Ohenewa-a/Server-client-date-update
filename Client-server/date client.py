from socket import *

HOST = "127.0.0.1"
PORT = 12345

client_socket = socket(AF_INET, SOCK_STREAM)

client_socket.connect((HOST, PORT))

date = client_socket.recv(1024).decode()

print("Date received from server:", date)

client_socket.close()