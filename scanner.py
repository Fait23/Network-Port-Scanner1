import socket
from concurrent.futures import ThreadPoolExecutor

COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 139, 443, 445, 3306, 3389, 5432, 8080]


def check_port(target, port, timeout=1.0):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        result = sock.connect_ex((target, port))
        if result == 0:
            try:
                service = socket.getservbyport(port)
            except OSError:
                service = "unknown"
            return port, service
    return None


def scan_host(target, ports=COMMON_PORTS):
    print(f"Scanning target: {target}\n" + "-" * 40)
    open_ports = []

    with ThreadPoolExecutor(max_workers=20) as executor:
        futures = [executor.submit(check_port, target, port) for port in ports]
        for future in futures:
            res = future.result()
            if res:
                open_ports.append(res)

    if not open_ports:
        print("No open common ports found.")
    else:
        for port, service in sorted(open_ports):
            print(f"[OPEN] Port {port:<5} | Service: {service}")


if __name__ == "__main__":
    host = input("Enter target host (e.g. 127.0.0.1 or scanme.nmap.org): ").strip()
    if host:
        scan_host(host)
