# Simple Port Scanner (Learning Tool)

A lightweight, multi-threaded Python-based port scanner built explicitly for **learning** networking fundamentals, TCP socket programming, and concurrency in Python. 

While heavy-duty tools like Nmap are industry standard for advanced network reconnaissance, building and studying this application helps learners understand what happens underneath the hood of network scanners.

## Purpose & Learning Goals
- **TCP Socket Programming:** Learn how Python's built-in `socket` library establishes raw TCP connections using `connect_ex()`.
- **Concurrency & Performance:** Understand how `concurrent.futures` (ThreadPoolExecutor) accelerates network I/O operations compared to slow sequential scanning.
- **Input Handling & Validation:** Practice robust validation for hostnames, IP addresses, and standard TCP port ranges (1–65535).
- **Data Serialization:** Learn how to structure and export runtime results to JSON for automation or logging.

## Features
- Multi-threaded scanning for high speed across port ranges
- Supports both domain names (e.g., `scanme.nmap.org`) and raw IP addresses
- Automatically saves structured scan reports to `scan_results.json`
- Clean, dependency-free Python implementation (uses standard library only)

## Requirements
- Python 3.6+
- No external packages required

## Installation & Usage

1. Clone or download the repository:
   ```bash
   git clone <your-repo-url>
   cd Simple-Port-Scanner
   ```

2. Run the script:
   ```bash
   python port_scanner.py
   ```

3. Follow the interactive prompts:
   - Enter a target IP or domain name.
   - Enter start and end ports (e.g., `1` to `1024`).

## Example Output
```text
========================================
      Python Educational Port Scanner
========================================
Enter target IP address or domain: scanme.nmap.org
Enter start port (1-65535): 20
Enter end port (1-65535): 80

[*] Target Resolved: scanme.nmap.org -> 45.33.32.156
[*] Scanning ports 20 to 80 using multi-threading...
[OPEN] Port 22
[OPEN] Port 80

========================================
              SCAN SUMMARY
========================================
Target: scanme.nmap.org (45.33.32.156)
Scanned Ports: 61
Time Taken: 1.42 seconds
Open Ports Found: [22, 80]
========================================

[+] Results successfully saved to scan_results.json
```

## Important Ethical Disclaimer
This tool is strictly for **educational purposes** and learning network programming. Only scan targets that you own or have explicit written permission to test. Unauthorized port scanning is illegal and violates network policies.

## License
MIT License