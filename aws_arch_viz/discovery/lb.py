def discover(session):
    elb = session.client("elbv2")
    lbs = elb.describe_load_balancers()["LoadBalancers"]
    nodes = []
    for lb in lbs:
        nodes.append({
            "type": "LoadBalancer",
            "id": lb["LoadBalancerName"],
            "vpc": lb.get("VpcId"),
            "scheme": lb.get("Scheme"),
            "dns": lb.get("DNSName"),
        })
    return nodes