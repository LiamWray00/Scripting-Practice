import sys

failed_logins = 0
invalid_user_attempts = 0
source_ip_counts = {}
failed_login_details = []

with open(sys.argv[1], "r", encoding="utf-8") as file:
    for line in file:
        if "Failed password" in line:
            failed_logins += 1
            parts = line.split()
            ip = parts[parts.index("from") + 1]
            source_ip_counts[ip] = source_ip_counts.get(ip, 0) + 1

            if "invalid user" in line:
                invalid_user_attempts += 1
                username = parts[parts.index("user") + 1]
            else:
                username = parts[parts.index("for") + 1]

            if username in ("admin", "root", "liam"):
                timestamp = " ".join(parts[:3])
                failed_login_details.append(
                    f"{timestamp} by {username} from {ip}"
                )

print(f"Total failed logins: {failed_logins}")

print(f"Invalid user attempts: {invalid_user_attempts}")

print("Top source IP's:")

top_sources = sorted(
    source_ip_counts.items(),
    key=lambda item: item[1],
    reverse=True
)[:3]

for ip, count in top_sources:
    print(f"{count:>7} from {ip}")

print("Information of all failed logins by root, admin, and liam:")
for detail in failed_login_details:
    print(detail)

