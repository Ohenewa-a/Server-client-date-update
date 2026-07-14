from socket import *
from datetime import datetime

from socket import *
from datetime import datetime

HOST = "127.0.0.1"
PORT = 12345

server_socket = socket(AF_INET, SOCK_STREAM)

# Allow quick reuse of the port
server_socket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)

server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"Date Server running on {HOST}:{PORT}")

while True:
    connection_socket, addr = server_socket.accept()
    print("Connected by", addr)

    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    connection_socket.send(current_date.encode())

    connection_socket.close()