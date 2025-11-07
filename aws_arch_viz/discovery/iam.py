def discover(session):
    iam = session.client("iam")
    roles = iam.list_roles()["Roles"]
    nodes = []
    for r in roles:
        nodes.append({
            "type": "IAM",
            "id": r["RoleName"],
            "arn": r["Arn"],
        })
    return nodes