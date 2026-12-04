import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 2222))
server.listen(1)
print("Waiting for one connection on port 2222...")

conn, addr = server.accept()
print("Connected from", addr)

conn.sendall(b"Login: ")
username = conn.recv(1024)
conn.sendall(b"Password: ")
password = conn.recv(1024)
print("Username:", username)
print("Password:", password)

conn.sendall(b"Access denied\r\n")
conn.close()
server.close()