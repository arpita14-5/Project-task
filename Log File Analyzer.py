from collections import Counter

def analyze_logs(logs):
    level_count = Counter()
    error_messages = []

    for log in logs:
        parts = log.split()
        level = parts[2]
        message = " ".join(parts[3:])

        level_count[level] += 1
        if level == "ERROR":
            error_messages.append(message)

    most_common_error = (
        Counter(error_messages).most_common(1)[0][0]
        if error_messages else None
    )

    result = dict(level_count)
    result["most_common_error"] = most_common_error
    return result

if __name__ == "__main__":
    # Sample log data
    logs = [
        "2023-10-01 10:00:00 INFO User logged in",
        "2023-10-01 10:05:00 ERROR Database connection failed",
        "2023-10-01 10:10:00 WARN High memory usage",
        "2023-10-01 10:15:00 ERROR Database connection failed",
        "2023-10-01 10:20:00 INFO Data processed successfully",
        "2023-10-01 10:25:00 ERROR Invalid input received"
    ]
    
    analysis = analyze_logs(logs)
    
    print("Log Analysis Results:")
    for level, count in analysis.items():
        if level != "most_common_error":
            print(f"{level}: {count}")
    
    print(f"Most Common Error: {analysis['most_common_error']}")
