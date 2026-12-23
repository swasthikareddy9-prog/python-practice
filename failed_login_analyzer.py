
# Failed Login Analyzer
# AI-Powered Log Forensics - Practice Module

logs = [
    {"user": "Aman", "event": "LOGIN_FAILED"},
    {"user": "Aman", "event": "LOGIN_FAILED"},
    {"user": "Aman", "event": "LOGIN_FAILED"},
    {"user": "Aman", "event": "LOGIN_SUCCESS"},
    {"user": "Rahul", "event": "LOGIN_SUCCESS"},
    {"user": "Priya", "event": "LOGIN_FAILED"},
    {"user": "Priya", "event": "LOGIN_SUCCESS"},
]

failed_attempts = {}

for log in logs:
    user = log["user"]
    event = log["event"]

    if event == "LOGIN_FAILED":
        if user in failed_attempts:
            failed_attempts[user] += 1
        else:
            failed_attempts[user] = 1

print("----- Failed Login Analysis -----")

for user, count in failed_attempts.items():
    print(user, ":", count, "failed attempts")

    if count >= 3:
        print("Warning: Repeated failed logins detected!")
