import socket, threading, db, detector

def handle(conn, addr):
    ip = addr[0]
    try:
        conn.settimeout(30)
        for _ in range(3):
            conn.sendall(b"login: ")
            user = conn.recv(256).decode(errors="ignore").strip()
            if not user: break
            conn.sendall(b"Password: ")
            pw = conn.recv(256).decode(errors="ignore").strip()
            db.add_event(ip, user[:50], pw[:50])
            detector.run()
            conn.sendall(b"Login incorrect\r\n")
    except Exception:
        pass
    finally:
        conn.close()

def main(host="127.0.0.1", port=2222):
    db.init()
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((host, port))
    s.listen(50)
    print(f"[+] Honeypot listening on {host}:{port}")
    while True:
        c, a = s.accept()
        threading.Thread(target=handle, args=(c, a), daemon=True).start()

if __name__ == "__main__":
    main()