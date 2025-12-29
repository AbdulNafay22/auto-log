import json
import csv
from datetime import datetime

def export_reports(detections):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    json_path = f"reports/report_{timestamp}.json"
    csv_path = f"reports/report_{timestamp}.csv"

    with open(json_path, "w") as jf:
        json.dump(detections, jf, indent=2)

    with open(csv_path, "w", newline="") as cf:
        writer = csv.DictWriter(cf, fieldnames=detections[0].keys())
        writer.writeheader()
        writer.writerows(detections)

    print(f"[+] Reports generated:\n- {json_path}\n- {csv_path}")
