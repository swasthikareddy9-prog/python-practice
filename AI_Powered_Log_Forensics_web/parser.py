def parse_logs(logs):

    parsed_logs = []

    for log in logs:

        log = log.strip()

        # -----------------------------
        # FORMAT 1
        # 2026-07-01 09:15:10 LOGIN_FAILED User: Aman IP: 192.168.1.15
        # -----------------------------
        if "User:" in log and "IP:" in log:

            parts = log.split()

            parsed_logs.append({
                "date": parts[0],
                "time": parts[1],
                "event": parts[2],
                "user": parts[4],
                "ip": parts[6]
            })

        # -----------------------------
        # FORMAT 2
        # CSV
        # -----------------------------
        elif "," in log:

            parts = log.split(",")

            # Skip header row
            if parts[0] == "date":
                continue

            parsed_logs.append({
                "date": parts[0],
                "time": parts[1],
                "event": parts[2],
                "user": parts[3],
                "ip": parts[4]
            })

        # -----------------------------
        # FORMAT 3
        # Apache Style
        # Example:
        # 192.168.1.10 - Rahul [01/Jul/2026:08:20:15] "LOGIN_SUCCESS"
        # -----------------------------
        elif "[" in log and "]" in log:

            parts = log.split()

            ip = parts[0]
            user = parts[2]

            datetime = log.split("[")[1].split("]")[0]

            date = datetime.split(":")[0]
            time = ":".join(datetime.split(":")[1:])

            event = log.split('"')[1]

            parsed_logs.append({
                "date": date,
                "time": time,
                "event": event,
                "user": user,
                "ip": ip
            })

    return parsed_logs