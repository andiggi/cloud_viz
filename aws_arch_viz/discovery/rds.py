def discover(session):
    rds = session.client("rds")
    dbs = rds.describe_db_instances()["DBInstances"]
    return [
        {
            "type": "RDS",
            "id": db["DBInstanceIdentifier"],
            "vpc": db.get("DBSubnetGroup", {}).get("VpcId"),
        }
        for db in dbs
    ]
