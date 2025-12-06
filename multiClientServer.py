import socket
import threading

def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    while True:
        data = conn.recv(1024)
        if not data:
            break
        print(f"[{addr}] {data.decode()}")
        conn.send(f"Echo: {data.decode()}".encode())
    conn.close()
    print(f"[DISCONNECTED] {addr}")


server_socket = socket.socket()
server_socket.bind(('localhost', 8080))
server_socket.listen()

print("Server is listening on port 8080...")

while True:
    conn, addr = server_socket.accept()
    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()
    print(f"Active connections: {threading.active_count() - 1}")
