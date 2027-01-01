servers = ["ec2-prod-mumbai-01", "ec2-prod-mumbai-02", "ec2-staging-01", "ec2-db-01"]
cpu_usages = [85, 42, 67, 91]

for i in range(len(servers)):
    server = servers[i]
    cpu = cpu_usages[i]

    if cpu >= 80:
        status = "ALERT: High CPU"
    elif cpu >= 60:
        status = "WARNING: Moderate CPU"
    else:
        status = "OK: Normal"

    print(f"{server} -> {cpu}% [{status}]")
