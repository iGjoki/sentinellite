from flask import Flask, jsonify, Response
import db

app = Flask(__name__)
db.init()

def q(c, sql):
    return [dict(r) for r in c.execute(sql).fetchall()]

@app.route("/api/stats")
def stats():
    with db.conn() as c:
        return jsonify(
            total=c.execute("SELECT COUNT(*) FROM events").fetchone()[0],
            ips=q(c, "SELECT ip, COUNT(*) n FROM events GROUP BY ip ORDER BY n DESC LIMIT 5"),
            users=q(c, "SELECT username, COUNT(*) n FROM events GROUP BY username ORDER BY n DESC LIMIT 5"),
            passwords=q(c, "SELECT password, COUNT(*) n FROM events GROUP BY password ORDER BY n DESC LIMIT 5"),
            alerts=q(c, "SELECT ip, rule, severity FROM alerts ORDER BY id DESC LIMIT 10"),
            timeline=q(c, "SELECT CAST(ts/60 AS INT) m, COUNT(*) n FROM events GROUP BY m ORDER BY m DESC LIMIT 15"),
        )

@app.route("/blocklist.txt")
def blocklist():
    with db.conn() as c:
        ips = [r[0] for r in c.execute("SELECT DISTINCT ip FROM alerts WHERE severity='HIGH'")]
    return Response("\n".join(ips), mimetype="text/plain")

PAGE = """<!doctype html><html><head><title>SentinelLite</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<style>
body{font-family:Segoe UI,sans-serif;background:#0f172a;color:#e2e8f0;margin:0;padding:20px}
h1{color:#38bdf8}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}
.card{background:#1e293b;border-radius:10px;padding:16px}.big{font-size:42px;color:#f87171}
table{width:100%;border-collapse:collapse}td{padding:4px 0;border-bottom:1px solid #334155}
.HIGH{color:#f87171;font-weight:bold}.MEDIUM{color:#fbbf24}
</style></head><body>
<h1>SentinelLite - Security Dashboard</h1>
<div class="grid">
 <div class="card"><div>Total attack attempts</div><div class="big" id="total">0</div></div>
 <div class="card"><h3>Attempts per minute</h3><canvas id="chart"></canvas></div>
 <div class="card"><h3>Top attacker IPs</h3><table id="ips"></table></div>
 <div class="card"><h3>Top usernames tried</h3><table id="users"></table></div>
 <div class="card"><h3>Top passwords tried</h3><table id="pw"></table></div>
 <div class="card"><h3>Alerts</h3><table id="alerts"></table></div>
</div>
<script>
let chart=new Chart(document.getElementById('chart'),{type:'line',
 data:{labels:[],datasets:[{label:'attempts',data:[],borderColor:'#38bdf8'}]}});
const rows=(id,a,f)=>document.getElementById(id).innerHTML=a.map(f).join('');
async function load(){
 const d=await (await fetch('/api/stats')).json();
 total.textContent=d.total;
 rows('ips',d.ips,x=>`<tr><td>${x.ip}</td><td>${x.n}</td></tr>`);
 rows('users',d.users,x=>`<tr><td>${x.username}</td><td>${x.n}</td></tr>`);
 rows('pw',d.passwords,x=>`<tr><td>${x.password}</td><td>${x.n}</td></tr>`);
 rows('alerts',d.alerts,x=>`<tr><td class="${x.severity}">${x.severity}</td><td>${x.ip}</td><td>${x.rule}</td></tr>`);
 const t=d.timeline.reverse();
 chart.data.labels=t.map(x=>new Date(x.m*60000).toLocaleTimeString());
 chart.data.datasets[0].data=t.map(x=>x.n);chart.update();
}
load();setInterval(load,3000);
</script></body></html>"""

@app.route("/")
def index():
    return PAGE

if __name__ == "__main__":
    app.run(port=5000)