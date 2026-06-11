from collections import Counter

ips = []

with open("../Logs/security_logs.txt", "r") as file:
    for line in file:
        if "from" in line:
            ip = line.strip().split("from ")[1]
            ips.append(ip)

counts = Counter(ips)

for ip, count in counts.items():
    if count >= 3:
        print(f"CORRELATED ALERT: Multiple events detected from {ip}")
