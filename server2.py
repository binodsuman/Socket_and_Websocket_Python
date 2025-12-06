import socket

server_socket = socket.socket()
server_socket.bind(('localhost', 8081))
server_socket.listen(1)

print("Server2 is listening on port 8080...")

conn, addr = server_socket.accept()
print(f"Connection from server2 {addr} has been established!")

while True:
    data = conn.recv(1024).decode()
    if not data:
        break
    print("Client Data at server 2: ", data)
    conn.send(f"Echo from Server 2: {data}".encode())
    
    #conn.sendall(data)
conn.close


