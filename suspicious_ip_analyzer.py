ip_failures = {}

with open("sample_ip_logs.txt", "r") as file:

    for line in file:

        username, event, ip_address = line.strip().split(",")

        if event == "LOGIN_FAILED":

            if ip_address in ip_failures:
                ip_failures[ip_address] += 1
            else:
                ip_failures[ip_address] = 1

print("IP Address Analysis Report")
print("---------------------------")

for ip_address, count in ip_failures.items():

    print("IP Address:", ip_address)
    print("Failed Attempts:", count)

    if count >= 3:
        print("WARNING: Repeated failed login activity!")

    print("---------------------------")
