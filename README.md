# Attack Detection & Response System

A Python-based Security Operations Center (SOC) simulation platform that monitors logs, detects malicious activities, generates alerts, and performs automated response actions such as IP blocking simulation and incident reporting.

---

## Features

### Log Monitoring

* Analyze security logs in real time
* Process authentication and security events

### Attack Detection

* Brute Force Login Detection
* Port Scan Detection
* Malware Activity Detection
* Suspicious PowerShell Detection

### Automated Response

* Alert Generation
* IP Blocking Simulation
* Incident Report Creation

### SOC Dashboard

* Security Metrics Overview
* Threat Distribution Visualization
* Incident Management
* Blocked IP Monitoring

---

## Project Structure

```text
attack-detection-response-system/
│
├── app.py
├── monitor.py
├── detector.py
├── responder.py
├── dashboard.py
│
├── logs/
│   └── security_logs.txt
│
├── alerts/
│   └── alerts.json
│
├── blocked_ips/
│   └── blocked.json
│
├── reports/
│   └── incident_report.json
│
├── rules/
│   └── detection_rules.json
│
├── templates/
│   ├── index.html
│   └── incidents.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       └── dashboard.js
│
├── tests/
│   └── test_detection.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Technologies Used

* Python 3
* Flask
* Bootstrap 5
* Chart.js
* JSON Data Storage
* Watchdog (optional for real-time monitoring)

---

## Detection Rules

| Attack Type      | Detection Method             |
| ---------------- | ---------------------------- |
| Brute Force      | Failed login threshold       |
| Port Scan        | Port scan keyword detection  |
| Malware          | Malware execution detection  |
| PowerShell Abuse | Encoded PowerShell detection |

---

## Installation

### Clone Repository

```bash
git clone https://github.com/dhillon65/attack-detection-response-system
cd attack-detection-response-system
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Detection Engine

```bash
python monitor.py
```

Example Output:

```text
[ALERT] Brute Force Attack | High | 192.168.1.100
[ALERT] Port Scan | Medium | 10.0.0.55
[ALERT] Malware Activity | Critical | Unknown
[ALERT] Suspicious PowerShell | High | Unknown
```

---

## Launching the Dashboard

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## Sample Security Events

```text
FAILED LOGIN from 192.168.1.100
PORT_SCAN detected from 10.0.0.55
MALWARE_EXECUTION detected on host WIN10
POWERSHELL_ENCODED_COMMAND from user admin
```

---

## Security Workflow

```text
Security Log
      │
      ▼
 Log Monitor
      │
      ▼
 Attack Detector
      │
      ▼
 Alert Generator
      │
      ▼
 Automated Response
      │
      ├── Block IP
      ├── Create Alert
      └── Generate Report
      │
      ▼
 SOC Dashboard
```

---

## Future Enhancements

* Real-Time Log Monitoring
* MITRE ATT&CK Mapping
* GeoIP Attacker Tracking
* PDF Incident Reports
* Email Alert Notifications
* Threat Intelligence Integration
* Attack Timeline Visualization
* Live Dashboard Updates
* User Authentication
* SIEM-Style Correlation Rules

---

## Skills Demonstrated

* Blue Team Operations
* SOC Monitoring
* Incident Response
* Detection Engineering
* Threat Detection
* Security Automation
* Log Analysis
* Cyber Defense

---

## Author

Satnam Singh

Cybersecurity Enthusiast | SOC Analyst Aspirant | Blue Team Practitioner
