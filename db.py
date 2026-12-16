import sqlite3, time

DB = "sentinel.db"

def conn():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c

def init():
    with conn() as c:
        c.execute("CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY, ts REAL, ip TEXT, username TEXT, password TEXT)")
        c.execute("CREATE TABLE IF NOT EXISTS alerts(id INTEGER PRIMARY KEY, ts REAL, ip TEXT, rule TEXT, severity TEXT)")

def add_event(ip, user, pw):
    with conn() as c:
        c.execute("INSERT INTO events(ts,ip,username,password) VALUES(?,?,?,?)", (time.time(), ip, user, pw))

def add_alert(ip, rule, sev):
    with conn() as c:
        recent = c.execute("SELECT 1 FROM alerts WHERE ip=? AND rule=? AND ts>?",
                           (ip, rule, time.time() - 300)).fetchone()
        if not recent:
            c.execute("INSERT INTO alerts(ts,ip,rule,severity) VALUES(?,?,?,?)", (time.time(), ip, rule, sev))