import socket
from honeypot.database import init_db, save_attempt

HOST = "127.0.0.1"
PORT = 2222

init_db()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(5)
print(f"Listening on {HOST}:{PORT}. Press Ctrl+C to stop.")

while True:
    conn, addr = server.accept()
    ip = addr[0]
    try:
        conn.sendall(b"Login: ")
        username = conn.recv(1024).decode("utf-8", errors="replace").strip()
        conn.sendall(b"Password: ")
        password = conn.recv(1024).decode("utf-8", errors="replace").strip()
        save_attempt(ip, username, password)
        print(f"Saved attempt from {ip}: {username}")
        conn.sendall(b"Access denied\r\n")
    except OSError:
        pass
    finally:
        conn.close()