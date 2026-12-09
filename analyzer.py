
import re
import csv
from collections import Counter

LOG_FILE = "sample_auth.log"
REPORT_FILE = "security_report.csv"
ALERT_THRESHOLD = 5

failed_attempts = Counter()
successful_logins = 0

print("\nLINUX AUTHENTICATION LOG ANALYZER")
print("=" * 40)

with open(LOG_FILE, "r", encoding="utf-8") as file:
    for line in file:

        if "Accepted password" in line:
            successful_logins += 1

        if "Failed password" in line:
            match = re.search(
                r"from (\d{1,3}(?:\.\d{1,3}){3})",
                line
            )

            if match:
                ip_address = match.group(1)
                failed_attempts[ip_address] += 1

print(f"Successful logins: {successful_logins}")
print(f"IPs with failed attempts: {len(failed_attempts)}")

alerts = []

for ip_address, count in failed_attempts.items():

    print(f"\nIP Address: {ip_address}")
    print(f"Failed attempts: {count}")

    if count >= ALERT_THRESHOLD:
        message = "Repeated failed login attempts"
        print(f"ALERT: {message}")
        alerts.append((ip_address, count, message))
    else:
        print("Status: Below alert threshold")

with open(REPORT_FILE, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "IP Address",
        "Failed Attempts",
        "Status"
    ])

    for ip_address, count in failed_attempts.items():

        status = (
            "Review required"
            if count >= ALERT_THRESHOLD
            else "Below threshold"
        )

        writer.writerow([ip_address, count, status])

print("\n" + "=" * 40)
print(f"Analysis complete. Alerts generated: {len(alerts)}")
print(f"Report saved as: {REPORT_FILE}")

