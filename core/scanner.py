import asyncio

class AsyncScanner:
    def __init__(self, target, ports, timeout=1):
        self.target = target
        self.ports = ports
        self.timeout = timeout
        self.open_ports = []

    async def scan_port(self, port):
        try:
            reader, writer = await asyncio.wait_for(
                asyncio.open_connection(self.target, port),
                timeout=self.timeout
            )
            writer.close()
            await writer.wait_closed()
            return port, True
        except Exception:
            return port, False

    async def run(self):
        tasks = [self.scan_port(port) for port in self.ports]
        results = await asyncio.gather(*tasks)

        self.open_ports = [port for port, status in results if status]
        return self.open_ports
