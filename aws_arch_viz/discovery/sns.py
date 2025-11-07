def discover(session):
    sns = session.client("sns")
    topics = sns.list_topics()["Topics"]
    nodes = []
    for t in topics:
        arn = t["TopicArn"]
        nodes.append({
            "type": "SNS",
            "id": arn.split(":")[-1],
            "arn": arn,
        })
    return nodes