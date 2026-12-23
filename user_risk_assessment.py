user_failures = {}

with open("sample_risk_logs.txt", "r") as file:

    for line in file:

        username, event = line.strip().split(",")

        if username not in user_failures:
            user_failures[username] = 0

        if event == "LOGIN_FAILED":
            user_failures[username] += 1


print("USER RISK ASSESSMENT REPORT")
print("---------------------------")

for username, failures in user_failures.items():

    risk_score = failures * 20

    if risk_score >= 60:
        risk_level = "HIGH RISK"
    else:
        risk_level = "LOW RISK"

    print("User:", username)
    print("Failed Attempts:", failures)
    print("Risk Score:", risk_score)
    print("Risk Level:", risk_level)
    print("---------------------------")
