import json
from datetime import datetime


class IncidentResponder:

    def __init__(
        self,
        alerts_file="alerts/alerts.json",
        blocked_file="blocked_ips/blocked.json",
        report_file="reports/incident_report.json"
    ):

        self.alerts_file = alerts_file
        self.blocked_file = blocked_file
        self.report_file = report_file

    def load_json(self, file_path):

        try:
            with open(file_path, "r") as file:
                return json.load(file)

        except:
            return []

    def save_json(self, file_path, data):

        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)

    def create_alert(self, alert):

        alerts = self.load_json(self.alerts_file)

        alert["timestamp"] = str(datetime.now())

        alerts.append(alert)

        self.save_json(self.alerts_file, alerts)

    def block_ip(self, ip):

        if ip == "Unknown":
            return

        blocked = self.load_json(self.blocked_file)

        if ip not in blocked:

            blocked.append(ip)

            self.save_json(self.blocked_file, blocked)

    def create_report(self, alert):

        reports = self.load_json(self.report_file)

        reports.append({
            "timestamp": str(datetime.now()),
            "incident": alert["type"],
            "severity": alert["severity"],
            "ip": alert["ip"]
        })

        self.save_json(self.report_file, reports)

    def respond(self, alert):

        self.create_alert(alert)

        self.block_ip(alert["ip"])

        self.create_report(alert)

        print(
            f"[ALERT] {alert['type']} | "
            f"{alert['severity']} | "
            f"{alert['ip']}"
        )