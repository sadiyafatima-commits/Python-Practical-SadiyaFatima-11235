# Structured Data ETL Pipeline
import csv
import json
import xml.etree.ElementTree as ET
import statistics

# Create CSV file
data = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Ali", "CSE", 85, "Pass"],
    [2, "Sara", "IT", 90, "Pass"],
    [3, "John", "CSE", 45, "Fail"],
    [4, "Aman", "IT", 75, "Pass"],
    [5, "Riya", "CSE", 95, "Pass"],
    [6, "Zoya", "ECE", 60, "Pass"],
    [7, "Rahul", "ECE", 40, "Fail"],
    [8, "Neha", "IT", 80, "Pass"],
    [9, "Arjun", "CSE", 70, "Pass"],
    [10, "Maya", "ECE", 55, "Fail"]
]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(data)

# Read CSV file
with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    records = list(reader)

# Filter records with score >= 60
filtered = [r for r in records if int(r["Score"]) >= 60]

# Calculate statistics
scores = [int(r["Score"]) for r in filtered]

print("Mean:", statistics.mean(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))
print("Count:", len(scores))

# Group statistics
groups = {}

for r in filtered:
    branch = r["Branch"]
    groups.setdefault(branch, []).append(int(r["Score"]))

for branch, values in groups.items():
    print(branch, "Mean:", statistics.mean(values),
          "Min:", min(values), "Max:", max(values),
          "Count:", len(values))

# Export JSON
with open("students.json", "w") as f:
    json.dump(filtered, f, indent=4)

# Export XML
root = ET.Element("Students")

for r in filtered:
    student = ET.SubElement(root, "Student")

    for key, value in r.items():
        ET.SubElement(student, key).text = value

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="unicode")

# Export HTML
with open("students.html", "w") as f:
    f.write("""
    <html>
    <head>
    <title>Student Report</title>
    <style>
    table {
        border-collapse: collapse;
        width: 100%;
    }
    th, td {
        border: 1px solid black;
        padding: 10px;
        text-align: center;
    }
    th {
        background-color: lightblue;
    }
    </style>
    </head>
    <body>
    <h2>Student Report</h2>
    <table>
    <tr>
    <th>ID</th><th>Name</th><th>Branch</th>
    <th>Score</th><th>Status</th>
    </tr>
    """)

    for r in filtered:
        f.write("<tr>")
        for value in r.values():
            f.write("<td>" + value + "</td>")
        f.write("</tr>")

    f.write("</table></body></html>")

print("ETL Pipeline Completed!")
print("CSV, JSON, XML and HTML files created successfully!")