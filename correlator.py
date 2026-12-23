def correlate_logs(parsed_logs):

    findings = []

    failed_users = {}
    failed_ips = {}
    ip_users = {}

    for log in parsed_logs:

        user = log["user"]
        event = log["event"]
        ip = log["ip"]
        time = log["time"]

        # Store all users using each IP
        if ip not in ip_users:
            ip_users[ip] = set()

        ip_users[ip].add(user)

        # Count failed logins
        if event == "LOGIN_FAILED":

            failed_users[user] = failed_users.get(user, 0) + 1
            failed_ips[ip] = failed_ips.get(ip, 0) + 1

        # Successful login checks
        elif event == "LOGIN_SUCCESS":

            # Brute-force attack
            if user in failed_users and failed_users[user] >= 5:

                findings.append(
                    f"Possible brute-force attack: {user} had {failed_users[user]} consecutive failed logins before a successful login."
                )

            # Suspicious login activity
            elif user in failed_users and failed_users[user] >= 2:

                findings.append(
                    f"Suspicious login activity: {user} had {failed_users[user]} failed login attempts before a successful login."
                )

            # Unusual login time detection (Office hours: 9 AM to 5 PM)

            hour = int(time.split(":")[0])

            if hour < 9 or hour >= 17:

                findings.append(
                     f"Unusual login time detected: User {user} logged in at {time} (outside office hours: 09:00-17:00)."
                )
 
    # Repeated failed login attempts
    for user, count in failed_users.items():

        if count >= 5:

            findings.append(
                f"Repeated failed login attempts detected for user: {user} ({count} attempts)."
            )

    # Suspicious IP addresses
    for ip, count in failed_ips.items():

        if count >= 5:

            findings.append(
                f"Suspicious IP detected: {ip} generated {count} failed login attempts."
            )

    # Multiple users using the same IP
    for ip, users in ip_users.items():

        if len(users) > 1:

            findings.append(
                f"Multiple users detected from the same IP: {ip} -> {', '.join(sorted(users))}"
            )

    return findings