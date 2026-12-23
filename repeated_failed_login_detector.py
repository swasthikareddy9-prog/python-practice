failed_attempts = {}

with open("sample_logs.txt", "r") as file:
    for line in file:
        username, event, ip_address = line.strip().split(",")

        if event == "LOGIN_FAILED":

            if username in failed_attempts:
                failed_attempts[username] += 1
            else:
                failed_attempts[username] = 1

print("Repeated Failed Login Report")
print("----------------------------")

for username, count in failed_attempts.items():

    print(username, ":", count, "failed attempts")

    if count >= 3:
        print("WARNING: Suspicious login activity detected!")
