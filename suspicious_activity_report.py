user_failures = {}
ip_failures = {}

total_logs = 0
successful_logins = 0
failed_logins = 0

with open("sample_report_logs.txt", "r") as file:

    for line in file:

        username, event, ip_address, login_time = line.strip().split(",")

        total_logs += 1

        if event == "LOGIN_FAILED":

            failed_logins += 1

            user_failures[username] = user_failures.get(username, 0) + 1

            ip_failures[ip_address] = ip_failures.get(ip_address, 0) + 1

        elif event == "LOGIN_SUCCESS":
            successful_logins += 1


print("SUSPICIOUS ACTIVITY REPORT")
print("==========================")

print("Total Logs:", total_logs)
print("Successful Logins:", successful_logins)
print("Failed Logins:", failed_logins)

print("\nUSER ANALYSIS")
print("-------------")

for username, count in user_failures.items():

    print(username, "-", count, "failed attempts")

    if count >= 3:
        print("WARNING: Suspicious activity detected!")


print("\nIP ADDRESS ANALYSIS")
print("-------------------")

for ip_address, count in ip_failures.items():

    print(ip_address, "-", count, "failed attempts")

    if count >= 3:
        print("WARNING: Repeated failures from this IP!")
