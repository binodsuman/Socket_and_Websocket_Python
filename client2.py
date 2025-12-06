import socket

client_socket = socket.socket()
client_socket.connect(('localhost', 8080))

# print the auto-assigned client port
# Optinal line, OS automatically assigns a random ephemeral port
print("Client connected from:", client_socket.getsockname())

while True:
    message = input("You2  : ")
    client_socket.send(message.encode())
    response = client_socket.recv(1024).decode()
    print("Server Response 2 : ", response)

