from datetime import datetime

start_time = 9
end_time = 17

with open("sample_time_logs.txt", "r") as file:

    print("Unusual Login Time Report")
    print("-------------------------")

    for line in file:

        username, event, login_time = line.strip().split(",")

        if event == "LOGIN_SUCCESS":

            time = datetime.strptime(login_time, "%H:%M")

            hour = time.hour

            if hour < start_time or hour >= end_time:
                print("User:", username)
                print("Login Time:", login_time)
                print("WARNING: Login outside normal working hours!")
                print("-------------------------")
