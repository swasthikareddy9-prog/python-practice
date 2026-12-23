user_events = {}

with open("sample_correlation_logs.txt", "r") as file:

    for line in file:

        username, event, login_time = line.strip().split(",")

        if username not in user_events:
            user_events[username] = []

        user_events[username].append(event)

print("Login Event Correlation Report")
print("--------------------------------")

for username, events in user_events.items():

    failed_count = events.count("LOGIN_FAILED")

    successful_count = events.count("LOGIN_SUCCESS")

    print("User:", username)
    print("Failed Logins:", failed_count)
    print("Successful Logins:", successful_count)

    if failed_count >= 3 and successful_count >= 1:
        print("WARNING: Multiple failed attempts followed by a successful login!")

    print("--------------------------------")
