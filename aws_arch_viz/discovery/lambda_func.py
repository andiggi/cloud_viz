def discover(session):
    lam = session.client("lambda")
    funcs = lam.list_functions()["Functions"]
    nodes = []
    for f in funcs:
        nodes.append({
            "type": "Lambda",
            "id": f["FunctionName"],
            "arn": f["FunctionArn"],
            "runtime": f.get("Runtime"),
            "vpc": f.get("VpcConfig", {}).get("VpcId"),
        })
    return nodes