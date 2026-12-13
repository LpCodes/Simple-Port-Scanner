import socket
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

def validate_input(host, start_port, end_port):
    """Validate user input for host (IP or domain name) and port range."""
    try:
        # Resolve hostname or validate IP address
        socket.gethostbyname(host)
        if not (1 <= start_port <= end_port <= 65535):
            raise ValueError("Port range must be between 1 and 65535.")
        return True
    except socket.gaierror:
        print("Error: Invalid IP address or domain name.")
        return False
    except ValueError as e:
        print(f"Error: {e}")
        return False

def scan_port(host, port, timeout=1):
    """Scan a single port on the host using TCP connect scanning."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            return port, result == 0
    except Exception:
        return port, False

def save_results(results, filename="scan_results.json"):
    """Save scan results to a JSON file."""
    try:
        scan_data = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "host": results["host"],
            "total_scanned": results["total_scanned"],
            "open_ports": results["open_ports"]
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(scan_data, f, indent=4)
        print(f"\n[+] Results successfully saved to {filename}")
    except Exception as e:
        print(f"Error saving results: {e}")

def main():
    """Main function to run the multi-threaded port scanner."""
    print("=" * 40)
    print("      Python Educational Port Scanner")
    print("=" * 40)
    
    host_input = input("Enter target IP address or domain: ").strip()
    try:
        start_port = int(input("Enter start port (1-65535): ").strip())
        end_port = int(input("Enter end port (1-65535): ").strip())
    except ValueError:
        print("Error: Ports must be numeric values.")
        return

    if not validate_input(host_input, start_port, end_port):
        return

    # Resolve domain to IP if applicable
    target_ip = socket.gethostbyname(host_input)
    print(f"\n[*] Target Resolved: {host_input} -> {target_ip}")
    print(f"[*] Scanning ports {start_port} to {end_port} using multi-threading...")
    
    start_time = time.time()
    open_ports = []
    total_ports = (end_port - start_port) + 1

    # Use ThreadPoolExecutor for fast parallel port scanning
    max_workers = min(100, total_ports) if total_ports > 0 else 10
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(scan_port, target_ip, port): port for port in range(start_port, end_port + 1)}
        
        for future in as_completed(futures):
            port, is_open = future.result()
            if is_open:
                open_ports.append(port)
                print(f"[OPEN] Port {port}")

    duration = time.time() - start_time
    open_ports.sort()

    print("\n" + "=" * 40)
    print("              SCAN SUMMARY")
    print("=" * 40)
    print(f"Target: {host_input} ({target_ip})")
    print(f"Scanned Ports: {total_ports}")
    print(f"Time Taken: {duration:.2f} seconds")
    if open_ports:
        print(f"Open Ports Found: {open_ports}")
    else:
        print("No open ports found.")
    print("=" * 40)

    results = {
        "host": host_input,
        "resolved_ip": target_ip,
        "total_scanned": total_ports,
        "open_ports": open_ports
    }
    save_results(results)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nScan interrupted by user.")
        sys.exit(0)