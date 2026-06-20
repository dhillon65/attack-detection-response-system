from flask import Flask, render_template
import json

app = Flask(__name__)


def load_json(file_path):
    try:
        with open(file_path, "r") as file:
            return json.load(file)
    except:
        return []


@app.route("/")
def dashboard():

    alerts = load_json("alerts/alerts.json")
    blocked_ips = load_json("blocked_ips/blocked.json")

    total_alerts = len(alerts)
    total_blocked = len(blocked_ips)

    critical = len([
        a for a in alerts
        if a["severity"] == "Critical"
    ])

    high = len([
        a for a in alerts
        if a["severity"] == "High"
    ])

    return render_template(
        "index.html",
        alerts=alerts,
        blocked_ips=blocked_ips,
        total_alerts=total_alerts,
        total_blocked=total_blocked,
        critical=critical,
        high=high
    )


@app.route("/incidents")
def incidents():

    alerts = load_json("alerts/alerts.json")

    return render_template(
        "incidents.html",
        alerts=alerts
    )


if __name__ == "__main__":
    app.run(debug=True)