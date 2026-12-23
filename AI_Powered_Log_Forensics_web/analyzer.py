def analyze_logs(parsed_logs):

    total_logs = len(parsed_logs)
    successful = 0
    failed = 0

    failed_users = {}
    all_users = {}

    for log in parsed_logs:

        user = log["user"]
        event = log["event"]

        # Count all users
        if user not in all_users:
            all_users[user] = 1
        else:
            all_users[user] += 1

        # Count successful logins
        if event == "LOGIN_SUCCESS":
            successful += 1

        # Count failed logins
        elif event == "LOGIN_FAILED":
            failed += 1

            if user not in failed_users:
                failed_users[user] = 1
            else:
                failed_users[user] += 1

    return {

        "total_logs": total_logs,
        "successful": successful,
        "failed": failed,
        "failed_users": failed_users,
        "all_users": all_users

    }