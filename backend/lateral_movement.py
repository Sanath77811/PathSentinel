def analyze_lateral_movement(graph):

    movements = []

    for node in graph.nodes():

        neighbors = list(graph.neighbors(node))

        if len(neighbors) > 0:

            movements.append({
                "source": node,
                "reachable": neighbors,
                "risk": "Potential lateral movement path"
            })

    return movements