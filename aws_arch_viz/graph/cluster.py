import networkx as nx


def clusterize(graph):
    clusters = []
    for component in nx.connected_components(graph):
        subgraph = graph.subgraph(component).copy()
        clusters.append(subgraph)
    return clusters
