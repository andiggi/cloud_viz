import networkx as nx

def build_graph(resources):
    g = nx.Graph()
    for r in resources:
        g.add_node(r["id"], **r)

    # Simple rules for inferred edges
    for a in resources:
        for b in resources:
            if a == b:
                continue
            # Connect by VPC
            if a.get("vpc") and a.get("vpc") == b.get("vpc"):
                g.add_edge(a["id"], b["id"], relation="same-vpc")
            # Connect LoadBalancer -> EC2/Lambda by VPC
            if a["type"] == "LoadBalancer" and b["type"] in ("EC2","Lambda") and a.get("vpc") == b.get("vpc"):
                g.add_edge(a["id"], b["id"], relation="routes-to")
            # Connect Lambda -> SNS (trigger)
            if a["type"] == "SNS" and b["type"] == "Lambda":
                g.add_edge(a["id"], b["id"], relation="event-trigger")
    return g