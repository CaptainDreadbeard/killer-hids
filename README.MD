🛡️ KILLER HIDS
A Python‑based Host Intrusion Detection System with Behavioral Ransomware Detection
KILLER HIDS is a lightweight, modular, and extensible Host Intrusion Detection System (HIDS) written in Python.
It monitors critical filesystem paths, detects unauthorized changes, and uses behavioral heuristics to identify early‑stage ransomware activity.

This project is designed to be:

Beginner‑friendly (easy to run, easy to extend)

Modular (clean architecture, event‑driven)

Security‑focused (FIM + ransomware heuristics)

Real‑world applicable (JSON logs, SQLite logs, CLI tools)

KILLER HIDS is ideal for learning, experimentation, home‑lab monitoring, and evolving into a full security product.

🚀 Features
🔍 File Integrity Monitoring (FIM)
KILLER HIDS continuously monitors configured directories and detects:

File creation

File deletion

File modification (SHA‑256 hash comparison)

Permission changes

Ownership changes

Size changes

Timestamp tampering

Supports recursive directory scanning with per‑path configuration.

🧠 Behavioral Ransomware Detection
KILLER HIDS includes early‑stage ransomware heuristics:

✔ High‑Entropy File Detection
Encrypted files exhibit high Shannon entropy.
KILLER HIDS tracks entropy changes and alerts when:

Entropy increases sharply

New entropy exceeds a suspicious threshold

✔ Metadata‑Aware Change Detection
Combines entropy with:

sudden size changes

rapid hash changes

timestamp anomalies

✔ Event‑Driven Alerts
All ransomware‑related events are published through the event bus:

high_entropy_file

file_modified

file_deleted

file_created

More heuristics (extension anomalies, burst‑write detection, meta‑events) are coming soon.

🧩 Architecture Overview
Code
robin-hids/
│
├── core/
│   ├── config.py        # Loads config.json, normalizes paths
│   ├── event_bus.py     # Pub/sub event system
│   ├── scheduler.py     # Interval-based task scheduler
│
├── fim/
│   ├── watcher.py       # Main FIM engine + ransomware heuristics
│   ├── baseline.py      # Baseline hashing + metadata collection
│
├── cli/
│   ├── main.py          # Starts the HIDS
│   ├── query.py         # Query SQLite logs
│
├── logs/
│   ├── events.db        # SQLite event log
│   ├── events.jsonl     # JSON log stream
│
└── config.json          # User configuration
The system is event‑driven:
The watcher publishes events → handlers log them → CLI tools query them.

⚙️ Installation
1. Clone the repository
bash
git clone https://github.com/yourusername/killer-hids.git
cd killer-hids
2. Install dependencies
bash
pip install -r requirements.txt
3. Configure monitored paths
Edit config.json:

json
{
  "fim_paths": [
    { "path": "/home/kali/fim_test_dir", "recursive": true }
  ],
  "scan_interval_seconds": 5,
  "alert_methods": ["console"]
}
▶️ Running KILLER HIDS
Start the HIDS:

bash
python -m cli.main
You’ll see:

Code
STARTING KILLER HIDS...
IMPORTING FIM WATCHER
FIM CHECK EXECUTED
KILLER HIDS is running
The watcher runs continuously in the background.

📊 Querying Events
Use the CLI query tool:

List all events
bash
python -m cli.query --all
Filter by event type
bash
python -m cli.query --type high_entropy_file
Filter by path
bash
python -m cli.query --path secret.txt
🧪 Testing Ransomware Detection
Try encrypting or compressing a file:

bash
openssl enc -aes-256-cbc -salt -in test.txt -out test.txt.enc
You should see:

Code
[high_entropy_file] Suspicious entropy increase detected
🛣️ Roadmap
Upcoming Features
Extension anomaly detection

Burst‑write / rapid‑change detection

Ransomware meta‑event engine

Process correlation (which PID modified the file)

Slack / Discord / Email alerting

Web dashboard

Kernel‑level monitoring (future)

Long‑term Goals
Package as a pip module

Systemd service integration

Windows support

Machine‑learning anomaly detection

🤝 Contributing
Pull requests are welcome!
This project is intentionally modular so contributors can add:

new event handlers

new ransomware heuristics

new CLI tools

new logging backends