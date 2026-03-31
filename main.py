import asyncio
import argparse

from core.scanner import AsyncScanner
from core.banner import grab_banner
from core.risk import detect_service, risk_score
from utils.resolver import resolve_target


async def run_scan(target, start_port, end_port):
    print(f"\n[+] Resolving target: {target}")
    try:
        ip = resolve_target(target)
    except Exception as e:
        print(f"[-] {e}")
        return
    print(f"[+] Target IP: {ip}")

    ports = list(range(start_port, end_port + 1))

    print(f"[+] Scanning {len(ports)} ports...\n")

    scanner = AsyncScanner(ip, ports)
    open_ports = await scanner.run()

    print(f"[+] Open ports found: {len(open_ports)}\n")

    results = []

    for port in open_ports:
        banner = await grab_banner(ip, port)
        service = detect_service(banner)
        risk = risk_score(port, service)

        result = {
            "port": port,
            "service": service,
            "risk": risk,
            "banner": banner
        }

        results.append(result)

        print(f"[+] Port {port}")
        print(f"    Service: {service}")
        print(f"    Risk: {risk}")
        if banner:
            print(f"    Banner: {banner[:100]}")
        print("-" * 40)

    return results


def main():
    parser = argparse.ArgumentParser(description="ReconX - Pro Network Scanner")
    parser.add_argument("--target", required=True, help="Target IP or domain")
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=1024)

    args = parser.parse_args()

    asyncio.run(run_scan(args.target, args.start, args.end))


if __name__ == "__main__":
    main()
