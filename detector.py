import time, db

SENSITIVE = {"root", "admin", "administrator", "oracle", "postgres", "test"}

def run():
    since = time.time() - 60
    with db.conn() as c:
        rows = c.execute("SELECT ip, username FROM events WHERE ts>?", (since,)).fetchall()
    per_ip = {}
    for r in rows:
        per_ip.setdefault(r["ip"], []).append(r["username"])
    for ip, users in per_ip.items():
        if len(users) >= 5:
            db.add_alert(ip, "Brute force (5+ attempts in 60s)", "HIGH")
        if len(set(users)) >= 3:
            db.add_alert(ip, "Credential stuffing (3+ usernames)", "MEDIUM")
        if SENSITIVE & set(u.lower() for u in users):
            db.add_alert(ip, "Privileged account targeted", "MEDIUM")