
# Linux Authentication Log Analyzer

## Project Overview
A Python-based security monitoring tool that analyzes Linux authentication logs and identifies repeated failed login attempts.

## Features
- Analyzes authentication log entries.
- Tracks failed login attempts by IP address.
- Identifies repeated login failures.
- Generates alerts using a configurable threshold.
- Exports findings into a CSV security report.

## Technologies
- Python
- Linux
- Regular Expressions
- CSV
- Git

## How It Works
The program reads sample authentication records, identifies successful and failed login events, and groups failed attempts by IP address.

When an IP address reaches the configured threshold, the tool generates an alert for further investigation.

## Testing
Tested using fictional authentication records containing successful and failed login events.

## Limitations
Repeated failed login attempts are indicators that may require investigation. They do not independently prove malicious activity.

## Disclaimer
All records used in this project are fictional and intended for educational purposes.
