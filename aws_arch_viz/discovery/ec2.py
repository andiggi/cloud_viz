import boto3

def discover(session):
    ec2 = session.client("ec2")
    instances = ec2.describe_instances()
    nodes = []
    for r in instances["Reservations"]:
        for i in r["Instances"]:
            nodes.append({
                "type": "EC2",
                "id": i["InstanceId"],
                "vpc": i.get("VpcId"),
                "subnet": i.get("SubnetId"),
                "sgs": [sg["GroupId"] for sg in i.get("SecurityGroups", [])],
            })
    return nodes
