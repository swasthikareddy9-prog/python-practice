failed_logins = 0
successful_logins = 0

with open("sample_logs.txt", "r") as file:
    for line in file:
        username, event, ip_address = line.strip().split(",")

        print("User:", username)
        print("Event:", event)
        print("IP Address:", ip_address)
        print("--------------------")

        if event == "LOGIN_FAILED":
            failed_logins += 1
        elif event == "LOGIN_SUCCESS":
            successful_logins += 1

print("\nLogin Statistics")
print("Total Logs:", failed_logins + successful_logins)
print("Successful Logins:", successful_logins)
print("Failed Logins:", failed_logins)
