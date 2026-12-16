# SentinelLite: Mini SIEM with Honeypot

## 1. Abstract
SentinelLite is a lightweight security monitoring system written in Python. It uses a fake login service (honeypot) to capture attack attempts, stores them in a database, detects suspicious behavior with rules, and shows everything on a live web dashboard.

## 2. Problem
Brute-force and credential-guessing attacks happen constantly, and small organizations often have no monitoring to notice them.

## 3. Objectives
- Detect attack attempts with a decoy service
- Record attacker data (IP, username, password tried)
- Raise alerts using detection rules
- Visualize activity in real time and export a blocklist

## 4. Related tools
Cowrie (honeypot), Fail2ban (auto-blocking), Wazuh and Splunk (SIEM). SentinelLite is a simplified educational version of these ideas.

## 5. Architecture
Attacker -> Honeypot (port 2222) -> SQLite DB -> Detector -> Alerts -> Flask Dashboard + Blocklist

| File | Purpose |
|---|---|
| honeypot.py | Fake login service that logs every attempt and never grants access |
| db.py | SQLite storage for events and alerts |
| detector.py | Rule engine that creates alerts |
| app.py | Flask web dashboard and blocklist endpoint |
| simulate.py | Fake attacker used for the demo (localhost only) |

## 6. Detection rules
| Rule | Condition | Severity |
|---|---|---|
| Brute force | 5+ attempts from one IP in 60 seconds | HIGH |
| Credential stuffing | 3+ different usernames from one IP | MEDIUM |
| Privileged account targeted | root, admin, oracle, etc. attempted | MEDIUM |

## 7. Implementation
Python, sockets, threading, SQLite, Flask, Chart.js.

## 8. Testing and results
Before the attack: ![before](screenshots/before.png)
After the attack: ![after](screenshots/after.png)
Blocklist: ![blocklist](screenshots/blocklist.png)

## 9. Ethics and safety
The honeypot listens only on localhost, never grants access, and the simulator attacks only the local machine. Never expose a honeypot to the internet without proper isolation.

## 10. Limitations and future work
GeoIP map, email alerts, automatic firewall blocking, machine-learning anomaly detection, Docker deployment.

## 11. Conclusion
SentinelLite shows how detection, logging, and visualization work together in a basic security monitoring pipeline.

## How to run
```
pip install flask
python honeypot.py
python app.py        # open http://127.0.0.1:5000
python simulate.py
```