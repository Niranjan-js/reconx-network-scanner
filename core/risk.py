def detect_service(banner):
    if not banner:
        return "Unknown"

    banner = banner.lower()

    if "apache" in banner:
        return "Apache"
    elif "nginx" in banner:
        return "Nginx"
    elif "ssh" in banner:
        return "SSH"
    elif "ftp" in banner:
        return "FTP"

    return "Unknown"

def risk_score(port, service):
    high_risk_ports = [21, 23, 3389]

    if port in high_risk_ports:
        return "HIGH"

    if service == "Unknown":
        return "MEDIUM"

    return "LOW"
