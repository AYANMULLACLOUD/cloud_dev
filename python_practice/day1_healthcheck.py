server_name="ec2-prod-mumbai-01"
cpu_usage = 65
memory_usage = 62

print(f"Checking health for : {server_name}")

if cpu_usage >= 80:
    print(f"ALERT: High CPU usage ({cpu_Usage}%)!")
elif cpu_usage >= 60 :
    print(f"WARNING: Moderate CPU Usage ({cpu_usage}%).")
else:
    print(f"ok: CPU USAGE IS NORMAL ({cpu_usage}%).")   

if memory_usage >= 80:
    print(f"ALERT: High Memory usage ({memory_usage}%)!")
else:
    print(f"OK: Memory usage is normal ({memory_usage}%).")     
