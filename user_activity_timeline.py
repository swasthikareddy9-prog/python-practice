user_timeline = {}

with open("sample_timeline_logs.txt", "r") as file:

    for line in file:

        username, event, login_time = line.strip().split(",")

        if username not in user_timeline:
            user_timeline[username] = []

        user_timeline[username].append((login_time, event))


print("USER ACTIVITY TIMELINE")
print("----------------------")

for username, events in user_timeline.items():

    print("\nUser:", username)

    events.sort()

    for login_time, event in events:
        print(login_time, "-", event)
