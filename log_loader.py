def load_logs():

    print("\nSelect Log Format")
    print("1. Standard Logs")
    print("2. CSV Logs")
    print("3. Apache Logs")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        filename = "data/sample_logs.txt"

    elif choice == "2":
        filename = "data/sample_logs.csv"

    elif choice == "3":
        filename = "data/apache_logs.txt"

    else:
        print("Invalid choice. Loading Standard Logs.")
        filename = "data/sample_logs.txt"

    with open(filename, "r") as file:
        logs = file.readlines()

    return logs