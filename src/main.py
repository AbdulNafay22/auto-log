from parser import parse_log
from detector import detect_bruteforce
from report import export_reports

LOG_FILE = "logs/sample.log"

def main():
    print("[*] Parsing logs...")
    events = parse_log(LOG_FILE)

    print("[*] Detecting suspicious activity...")
    detections = detect_bruteforce(events)

    if detections:
        export_reports(detections)
    else:
        print("[✓] No suspicious activity detected")

if __name__ == "__main__":
    main()
