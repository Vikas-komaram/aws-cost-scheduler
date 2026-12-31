import boto3

ec2 = boto3.client("ec2")


def lambda_handler(event, context):
    action = event.get("action")
    if action not in ("start", "stop"):
        raise ValueError("action must be 'start' or 'stop'")
    state = "running" if action == "stop" else "stopped"
    pages = ec2.get_paginator("describe_instances").paginate(Filters=[
        {"Name": "tag:AutoSchedule", "Values": ["true"]},
        {"Name": "instance-state-name", "Values": [state]},
    ])
    ids = [i["InstanceId"] for p in pages for r in p["Reservations"] for i in r["Instances"]]
    if ids:
        getattr(ec2, f"{action}_instances")(InstanceIds=ids)
    print(f"{action}: {ids}")
    return {"action": action, "instances": ids}
