import os

def export(clusters, outdir):
    os.makedirs(outdir, exist_ok=True)
    for idx, g in enumerate(clusters, 1):
        path = os.path.join(outdir, f"cluster-{idx}.d2")
        with open(path, "w") as f:
            f.write("direction: right\\n")
            for n, data in g.nodes(data=True):
                f.write(f"{n}: {data.get('type','Resource')}\\n")
            for a, b, d in g.edges(data=True):
                f.write(f"{a} -> {b}: {d.get('relation','connected')}\\n")