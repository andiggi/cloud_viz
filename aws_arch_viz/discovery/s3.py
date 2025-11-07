def discover(session):
    s3 = session.client("s3")
    buckets = s3.list_buckets()["Buckets"]
    return [{"type": "S3", "id": b["Name"]} for b in buckets]
