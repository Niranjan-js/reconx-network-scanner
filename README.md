# ReconX — Async Network Port Scanner

A lightweight asynchronous TCP port scanner written in Python using `asyncio`. ReconX resolves a target hostname or IP, scans a configurable port range concurrently, attempts HTTP banner grabbing on open ports, identifies common services, and assigns a basic risk level.

---

## Features

- **Async Concurrent Scanning (`core/scanner.py`)** — Scans TCP ports concurrently with `asyncio.open_connection` and configurable timeout (default: `1s`).
- **Hostname Resolution (`utils/resolver.py`)** — Resolves domain names to IPv4 addresses via `socket.gethostbyname`.
- **Banner Grabbing (`core/banner.py`)** — Connects to open ports, sends a generic HTTP `HEAD` probe, and captures up to 1024 bytes of response text.
- **Service Detection & Risk Scoring (`core/risk.py`)** — Identifies `Apache`, `Nginx`, `SSH`, and `FTP` banners and assigns risk labels (`HIGH` for ports `21`, `23`, `3389`; `MEDIUM` for unknown services; `LOW` otherwise).
- **Presentation Deck** — Includes `ReconX_Niranjan_Final.pptx`.

---

## Project Structure

```text
reconx-network-scanner/
├── main.py                    # CLI entry point (argparse + asyncio runner)
├── core/
│   ├── scanner.py             # AsyncScanner class
│   ├── banner.py              # grab_banner coroutine
│   └── risk.py                # detect_service & risk_score helpers
├── utils/
│   └── resolver.py            # DNS hostname resolution
└── ReconX_Niranjan_Final.pptx # Internship project presentation
```

---

## Usage

Requires **Python 3.8+** (uses only the Python standard library — no external packages needed).

```bash
git clone https://github.com/Niranjan-js/reconx-network-scanner.git
cd reconx-network-scanner

# Scan default ports 1-1024 on localhost
python main.py --target 127.0.0.1

# Scan a custom port range
python main.py --target scanme.example --start 20 --end 443
```

### CLI Arguments

| Flag | Required | Default | Description |
| --- | --- | --- | --- |
| `--target` | Yes | — | Target IP address or domain name |
| `--start` | No | `1` | Starting TCP port |
| `--end` | No | `1024` | Ending TCP port |

---

## Legal & Ethical Notice

Use ReconX **only** on systems and networks you own or have explicit written authorization to test.

## Author

**S. Niranjan** · [GitHub](https://github.com/Niranjan-js) · [LinkedIn](https://www.linkedin.com/in/niranjan-niran-0145302a5)
