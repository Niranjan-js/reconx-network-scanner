import socket

def resolve_target(target):
    try:
        return socket.gethostbyname(target)
    except Exception as e:
        raise Exception(f"Resolution failed: {e}")
