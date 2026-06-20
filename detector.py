import json
import re
from collections import defaultdict


class AttackDetector:

    def __init__(self, rules_file="rules/detection_rules.json"):
        with open(rules_file, "r") as file:
            self.rules = json.load(file)

        self.failed_logins = defaultdict(int)

    def extract_ip(self, line):
        match = re.search(
            r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
            line
        )

        if match:
            return match.group()

        return "Unknown"

    def detect(self, log_line):

        alerts = []

        ip = self.extract_ip(log_line)

        # Brute Force Detection
        if self.rules["brute_force"]["keyword"] in log_line:

            self.failed_logins[ip] += 1

            if self.failed_logins[ip] >= self.rules["brute_force"]["threshold"]:

                alerts.append({
                    "type": "Brute Force Attack",
                    "severity": self.rules["brute_force"]["severity"],
                    "ip": ip,
                    "log": log_line
                })

        # Port Scan Detection
        if self.rules["port_scan"]["keyword"] in log_line:

            alerts.append({
                "type": "Port Scan",
                "severity": self.rules["port_scan"]["severity"],
                "ip": ip,
                "log": log_line
            })

        # Malware Detection
        if self.rules["malware"]["keyword"] in log_line:

            alerts.append({
                "type": "Malware Activity",
                "severity": self.rules["malware"]["severity"],
                "ip": ip,
                "log": log_line
            })

        # PowerShell Detection
        if self.rules["powershell"]["keyword"] in log_line:

            alerts.append({
                "type": "Suspicious PowerShell",
                "severity": self.rules["powershell"]["severity"],
                "ip": ip,
                "log": log_line
            })

        return alerts