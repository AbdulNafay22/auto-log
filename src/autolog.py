import re
from collections import Counter

LOG_PATTERN = re.compile(
    r'(?P<ip>\d+\.\d+\.\d+\.\d+).*?(failed|error|invalid)',
    re.IGNORECASE
)

def parse_logs(path):
    attempts = Counter()
    total = 0

    with open(path, "r", errors="ignore") as file:
        for line in file:
            total += 1
            match = LOG_PATTERN.search(line)
            if match:
                ip = match.group("ip")
                attempts[ip] += 1

    return total, attempts


def detect_threats(attempts, threshold=4):
    return {ip: count for ip, count in attempts.items() if count >= threshold}


def main():
    log_file = input("Enter log file path: ").strip()

    total, attempts = parse_logs(log_file)
    threats = detect_threats(attempts)

    print("\n=== AutoLog Report ===")
    print(f"Total log entries scanned: {total}\n")

    if not threats:
        print("No suspicious activity detected.")
    else:
        print("⚠️ Suspicious IPs detected:")
        for ip, count in threats.items():
            print(f"  {ip} → {count} suspicious events")


if __name__ == "__main__":
    main()
