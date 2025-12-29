from collections import defaultdict
from datetime import timedelta

def detect_bruteforce(events, threshold=5, window_minutes=2):
    suspicious = []
    attempts = defaultdict(list)

    for e in events:
        if e["event"] == "FAILED_LOGIN":
            attempts[e["ip"]].append(e["timestamp"])

    for ip, times in attempts.items():
        times.sort()
        for i in range(len(times)):
            window = [t for t in times if times[i] <= t <= times[i] + timedelta(minutes=window_minutes)]
            if len(window) >= threshold:
                suspicious.append({
                    "ip": ip,
                    "attempts": len(window),
                    "severity": "HIGH" if len(window) >= 7 else "MEDIUM"
                })
                break

    return suspicious
