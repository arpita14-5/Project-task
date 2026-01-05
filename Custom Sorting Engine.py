
# Sample employee data
employees = [
    {"name": "Ajay", "age": 22, "salary": 25000},
    {"name": "Rahul", "age": 25, "salary": 40000},
    {"name": "Kiran", "age": 21, "salary": 30000}
]

# Sort by salary (descending)
salary_sort = sorted(employees, key=lambda x: x["salary"], reverse=True)

# Sort by age, then salary
age_salary_sort = sorted(employees, key=lambda x: (x["age"], x["salary"]))

# Dynamic sorting
def custom_sort(data, keys):
    return sorted(data, key=lambda x: tuple(x[k] for k in keys))

if __name__ == "__main__":
    print("Original Data:")
    for emp in employees:
        print(f"Name: {emp['name']}, Age: {emp['age']}, Salary: ${emp['salary']}")

    print("\nSorted by Salary (Descending):")
    for emp in salary_sort:
        print(f"Name: {emp['name']}, Age: {emp['age']}, Salary: ${emp['salary']}")

    print("\nSorted by Age, then Salary:")
    for emp in age_salary_sort:
        print(f"Name: {emp['name']}, Age: {emp['age']}, Salary: ${emp['salary']}")

    print("\nDynamic Sorting Examples:")
    # Sort by name
    name_sort = custom_sort(employees, ["name"])
    print("Sorted by Name:")
    for emp in name_sort:
        print(f"Name: {emp['name']}, Age: {emp['age']}, Salary: ${emp['salary']}")

    # Sort by age descending, then salary
    age_desc_salary = sorted(employees, key=lambda x: (-x["age"], x["salary"]))
    print("\nSorted by Age (Descending), then Salary:")
    for emp in age_desc_salary:
        print(f"Name: {emp['name']}, Age: {emp['age']}, Salary: ${emp['salary']}")
