from datetime import datetime

def parse_log(file_path):
    events = []

    with open(file_path, "r") as file:
        for line in file:
            parts = line.strip().split()
            timestamp = datetime.strptime(
                f"{parts[0]} {parts[1]}", "%Y-%m-%d %H:%M:%S"
            )
            event_type = parts[2]
            user = parts[3].split("=")[1]
            ip = parts[4].split("=")[1]

            events.append({
                "timestamp": timestamp,
                "event": event_type,
                "user": user,
                "ip": ip
            })

    return events
