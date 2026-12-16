import socket, random, time

USERS = ["root", "admin", "test", "oracle", "user", "postgres"]
PASSWORDS = ["123456", "password", "admin", "qwerty", "letmein", "root"]

def attack(rounds=4):
    for _ in range(rounds):
        s = socket.socket()
        s.connect(("127.0.0.1", 2222))
        for _ in range(3):
            s.recv(100)
            s.sendall(random.choice(USERS).encode() + b"\n")
            s.recv(100)
            s.sendall(random.choice(PASSWORDS).encode() + b"\n")
            s.recv(100)
            time.sleep(0.2)
        s.close()
    print("Simulated attack finished.")

if __name__ == "__main__":
    attack()