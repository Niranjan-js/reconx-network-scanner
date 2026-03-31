import asyncio

async def grab_banner(target, port):
    try:
        reader, writer = await asyncio.open_connection(target, port)

        # Send generic probe
        writer.write(b"HEAD / HTTP/1.0\r\n\r\n")
        await asyncio.wait_for(writer.drain(), timeout=1)

        data = await asyncio.wait_for(reader.read(1024), timeout=2)

        writer.close()
        await writer.wait_closed()

        return data.decode(errors="ignore").strip()
    except Exception:
        return None
