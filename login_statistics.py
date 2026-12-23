
# Login Statistics Analyzer
# AI-Powered Log Forensics - Practice Module

logs = [
    {"user": "Rahul", "event": "LOGIN_SUCCESS"},
    {"user": "Aman", "event": "LOGIN_FAILED"},
    {"user": "Aman", "event": "LOGIN_FAILED"},
    {"user": "Priya", "event": "LOGIN_SUCCESS"},
    {"user": "Aman", "event": "LOGIN_SUCCESS"},
    {"user": "Rohan", "event": "LOGIN_FAILED"},
    {"user": "Rohan", "event": "LOGIN_SUCCESS"}
]

successful = 0
failed = 0

for log in logs:

    if log["event"] == "LOGIN_SUCCESS":
        successful += 1

    elif log["event"] == "LOGIN_FAILED":
        failed += 1

print("----- Login Statistics -----")
print("Total Logs:", len(logs))
print("Successful Logins:", successful)
print("Failed Logins:", failed)

print("----- Analysis -----")

if failed > successful:
    print("Warning: Failed login attempts are higher.")
else:
    print("Login activity is within the observed pattern.")
