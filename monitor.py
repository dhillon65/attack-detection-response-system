from detector import AttackDetector
from responder import IncidentResponder


class LogMonitor:

    def __init__(self):

        self.detector = AttackDetector()

        self.responder = IncidentResponder()

    def monitor_file(self, log_file):

        with open(log_file, "r") as file:

            lines = file.readlines()

            for line in lines:

                line = line.strip()

                if not line:
                    continue

                alerts = self.detector.detect(line)

                for alert in alerts:

                    self.responder.respond(alert)


if __name__ == "__main__":

    monitor = LogMonitor()

    monitor.monitor_file(
        "logs/security_logs.txt"
    )