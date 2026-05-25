import nmap

def run_scan(target):
    scanner = nmap.PortScanner()

    scanner.scan(target, arguments='-F')

    results = []

    for host in scanner.all_hosts():
        host_data = {
            "host": host,
            "ports": []
        }

        for proto in scanner[host].all_protocols():
            ports = scanner[host][proto].keys()

            for port in ports:
                host_data["ports"].append({
                    "port": port,
                    "service": scanner[host][proto][port]['name']
                })

        results.append(host_data)

    return results