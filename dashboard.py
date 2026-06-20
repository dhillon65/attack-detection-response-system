import json


class DashboardData:

    @staticmethod
    def load_alerts():

        try:
            with open("alerts/alerts.json", "r") as file:
                return json.load(file)

        except:
            return []

    @staticmethod
    def load_blocked_ips():

        try:
            with open(
                "blocked_ips/blocked.json",
                "r"
            ) as file:

                return json.load(file)

        except:
            return []

    @staticmethod
    def get_statistics():

        alerts = DashboardData.load_alerts()

        blocked = DashboardData.load_blocked_ips()

        return {
            "alerts": len(alerts),
            "blocked": len(blocked)
        }