import socket
import argparse
from concurrent.futures import ThreadPoolExecutor

def scan_port(host, port, timeout):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        if sock.connect_ex((host, port)) == 0:
            try:
                service = socket.getservbyport(port, "tcp")
            except:
                service = "unknown"
            return port, service
    return None

def main():
    parser = argparse.ArgumentParser(description="Simple TCP Port Scanner")
    parser.add_argument("host", help="Target IP")
    parser.add_argument("--start", type=int, default=1, help="Start port")
    parser.add_argument("--end", type=int, default=1024, help="End port")
    args = parser.parse_args()

    target_ip = socket.gethostbyname(args.host)
    print(f"Scanning target: {target_ip}")

    ports = range(args.start, args.end + 1)
    with ThreadPoolExecutor(max_workers=50) as executor:
        results = executor.map(lambda p: scan_port(target_ip, p, 0.5), ports)
        
    for result in results:
        if result:
            print(f"Port {result[0]}: Open ({result[1]})")

if _name_ == "_main_":
    main()
