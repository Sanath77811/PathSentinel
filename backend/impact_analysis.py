def analyze_attack_impact(graph):

    impacts = []

    for node in graph.nodes():

        connected_nodes = list(graph.neighbors(node))

        if len(connected_nodes) > 0:

            impacts.append({
                "target": node,
                "affected_systems": connected_nodes,
                "impact_level": "High"
            })

    return impacts