import csv
import json
students = []
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students.append({
            "name": row["name"],
            "marks": float(row["marks"])
        })
total = 0

for student in students:
    total += student["marks"]

average = total / len(students)
summary = {
    "total_students": len(students),
    "average_marks": average,
    "students": students
}

with open("summary.json", "w") as file:
    json.dump(summary, file, indent=4)
print("CSV processed successfully.")
print("Average marks:", average)
print("Summary saved to summary.json")