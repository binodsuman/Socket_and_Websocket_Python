import socket

server_socket = socket.socket()
server_socket.bind(('localhost', 8080))
server_socket.listen(1)

print("Server is listening on port 8080...")

conn, addr = server_socket.accept()
print(f"Connection from {addr} has been established!")

while True:
    data = conn.recv(1024).decode()
    if not data:
        break
    print("Client Data : ", data)
    conn.send(f"Echo: {data}".encode())
    
    #conn.sendall(data)
conn.close


