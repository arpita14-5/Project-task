def analyze_students(students):
    result = {}
    topper = ("", 0)

    for name, marks in students:
        avg = round(sum(marks) / len(marks), 2)

        if avg >= 85:
            status = "Distinction"
        elif avg >= 50:
            status = "Pass"
        else:
            status = "Fail"

        result[name] = {"average": avg, "status": status}

        if avg > topper[1]:
            topper = (name, avg)

    return result, topper

if __name__ == "__main__":
    # Sample student data
    students = [
        ("Alice", [85, 90, 88]),
        ("Bob", [70, 75, 80]),
        ("Charlie", [45, 50, 55]),
        ("David", [95, 92, 98])
    ]
    
    results, topper = analyze_students(students)
    
    print("Student Performance Analysis:")
    for name, data in results.items():
        print(f"{name}: Average = {data['average']}, Status = {data['status']}")
    
    print(f"\nTopper: {topper[0]} with average {topper[1]}")
