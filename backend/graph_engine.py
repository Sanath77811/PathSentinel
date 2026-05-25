import networkx as nx

def build_graph(scan_data):
    G = nx.Graph()

    for host in scan_data:
        host_name = host["host"]

        G.add_node(host_name, type="host")

        for port in host["ports"]:
            service_node = f"{port['service']}:{port['port']}"

            G.add_node(service_node, type="service")

            G.add_edge(host_name, service_node)

    return G