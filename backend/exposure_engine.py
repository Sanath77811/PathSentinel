def calculate_exposure(scan_data):

    score = 0
    findings = []

    risky_ports = {
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        3306: "MySQL",
        3389: "RDP"
    }

    for host in scan_data:

        for port in host["ports"]:

            port_number = port["port"]

            if port_number in risky_ports:

                score += 15

                findings.append({
                    "port": port_number,
                    "service": port["service"],
                    "risk": "High"
                })

            else:
                score += 5

    if score > 100:
        score = 100

    return {
        "exposure_score": score,
        "findings": findings
    }