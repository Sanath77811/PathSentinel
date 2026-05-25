def detect_choke_points(graph):

    choke_points = []

    for node in graph.nodes():

        connections = len(list(graph.neighbors(node)))

        if connections >= 2:

            choke_points.append({
                "node": node,
                "connections": connections,
                "risk": "Critical Choke Point"
            })

    return choke_points