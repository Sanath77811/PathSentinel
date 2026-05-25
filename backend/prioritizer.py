def prioritize_threats(scan_data):

    priorities = []

    critical_ports = {
        21: "FTP",
        23: "Telnet",
        3389: "RDP"
    }

    high_ports = {
        22: "SSH",
        3306: "MySQL"
    }

    for host in scan_data:

        for port in host["ports"]:

            port_number = port["port"]

            if port_number in critical_ports:

                priorities.append({
                    "priority": "Critical",
                    "service": port["service"],
                    "port": port_number,
                    "reason": "Highly sensitive service exposed"
                })

            elif port_number in high_ports:

                priorities.append({
                    "priority": "High",
                    "service": port["service"],
                    "port": port_number,
                    "reason": "Potential remote access exposure"
                })

            else:

                priorities.append({
                    "priority": "Medium",
                    "service": port["service"],
                    "port": port_number,
                    "reason": "Service exposed"
                })

    return priorities