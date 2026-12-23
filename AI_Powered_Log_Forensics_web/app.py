from log_loader import load_logs
from parser import parse_logs
from analyzer import analyze_logs
from correlator import correlate_logs
from ai_module import predict_risk
from report_generator import generate_report
from timeline import build_timeline

print("========================================")
print(" AI Powered Log Forensics System ")
print("========================================")

print("\n1. Load Logs")
print("2. Exit")

choice = input("\nEnter your choice: ")

if choice == "1":

    # Step 1: Load Logs
    logs = load_logs()

    # Step 2: Parse Logs
    parsed_logs = parse_logs(logs)

    # Step 3: Analyze Logs
    analysis = analyze_logs(parsed_logs)

    # Step 4: Correlate Events
    correlation = correlate_logs(parsed_logs)

    # Step 5: Build User Timelines
    timelines = build_timeline(parsed_logs)

    # Step 6: AI Risk Prediction
    risk_report = predict_risk(analysis, correlation)

    # Investigation Summary
    print("\n========== Investigation Summary ==========\n")

    print("Total Logs:", analysis["total_logs"])
    print("Successful Logins:", analysis["successful"])
    print("Failed Logins:", analysis["failed"])

    print("\nFailed Users:")

    for user, count in analysis["failed_users"].items():
        print(user, "->", count)

    # Correlation Report
    print("\n========== Correlation Report ==========\n")

    if len(correlation) == 0:
        print("No suspicious patterns detected.")
    else:
        for finding in correlation:
            print(finding)

    # AI Risk Assessment
    print("\n========== AI Risk Assessment ==========\n")

    for item in risk_report:
        print("User:", item["user"])
        print("Risk Score:", str(item["score"]) + "/100")
        print("Risk Level:", item["risk"])

        print("Reasons:")

        for reason in item["reasons"]:
            print("-", reason)

        print()

    # User Timelines
    print("\n========== USER TIMELINES ==========\n")

    for user, data in timelines.items():

        print("User:", user)

        for event in data["events"]:
            print(event["time"], "->", event["event"])

        print("Conclusion:", data["conclusion"])
        print()

    # Generate Report
    generate_report(analysis, correlation, risk_report)

elif choice == "2":

    print("Goodbye!")

else:

    print("Invalid Choice")