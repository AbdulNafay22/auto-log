# AutoLog

AutoLog is a Python-based log analysis tool that scans system or authentication logs to identify suspicious patterns such as repeated failed login attempts from the same source.

The project is intentionally designed as a small but extensible security-style tool, similar to internal utilities used in backend, DevOps, or security-focused environments.

---

## Features

- Parses raw log files line by line
- Detects repeated failed login attempts
- Aggregates activity by IP address
- Simple alert-style summaries
- Clean, readable, and extensible Python code

---

## Project Structure

autolog/
│
├── src/
│   └── autolog.py        # Core log parsing and analysis logic
│
├── logs/
│   └── sample.log        # Example log file for testing
│
└── README.md             # Project documentation

---

## How It Works

1. Reads a log file as input
2. Searches for failed authentication attempts
3. Extracts IP addresses from matching lines
4. Counts repeated failures per IP
5. Prints a summary of suspicious activity

---

## Example Input

Jan 12 10:15:32 server sshd[1234]: Failed password for invalid user admin from 192.168.1.10
Jan 12 10:15:35 server sshd[1234]: Failed password for invalid user admin from 192.168.1.10

---

## Example Output

Suspicious Activity Detected:
IP Address: 192.168.1.10
Failed Attempts: 2

---

## Usage

Run the analyzer by providing a log file path:

python src/autolog.py logs/sample.log

---

## Why This Project

Log analysis is a foundational concept in:
- System administration
- Backend infrastructure
- Cybersecurity
- DevOps workflows

AutoLog focuses on clarity, correctness, and real-world relevance rather than unnecessary complexity.

---

## Possible Improvements

- Time-window based detection
- Configurable thresholds
- JSON or CSV output
- CLI arguments
- Real-time log monitoring

---

## License

This project is open for learning and experimentation.
