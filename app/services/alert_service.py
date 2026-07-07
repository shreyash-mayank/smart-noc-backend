from datetime import datetime


def generate_alert(cpu, memory):

    alerts = []

    if cpu > 80:
        alerts.append({
            "type": "CPU",
            "message": "High CPU Usage",
            "time": str(datetime.now())
        })

    if memory > 80:
        alerts.append({
            "type": "Memory",
            "message": "High Memory Usage",
            "time": str(datetime.now())
        })

    return alerts