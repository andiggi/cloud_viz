import os, json

def analyze(graph):
    hints = []
    for n, data in graph.nodes(data=True):
        t = data.get("type")
        if t == "EC2" and data.get("sgs") and "0.0.0.0" in str(data.get("sgs")):
            hints.append({"resource": n, "hint": "EC2 may have open SecurityGroup"})
        if t == "S3" and "public" in n.lower():
            hints.append({"resource": n, "hint": "S3 bucket may be public"})
        if t == "IAM" and "admin" in n.lower():
            hints.append({"resource": n, "hint": "IAM role may be overly privileged"})
        if t == "LoadBalancer" and data.get("scheme") == "internet-facing":
            hints.append({"resource": n, "hint": "Public-facing Load Balancer"})
    return hints

def save(hints, outdir):
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "security-report.json"), "w") as f:
        json.dump(hints, f, indent=2)