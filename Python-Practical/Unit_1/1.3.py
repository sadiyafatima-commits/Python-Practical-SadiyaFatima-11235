# Immutable Student Gradebook Analytics

n = int(input("Enter number of students: "))

students = []

for i in range(n):
    roll = int(input("Enter roll number: "))
    name = input("Enter name: ")

    m1 = int(input("Enter marks 1: "))
    m2 = int(input("Enter marks 2: "))
    m3 = int(input("Enter marks 3: "))
    m4 = int(input("Enter marks 4: "))

    students.append((roll, name, (m1, m2, m3, m4)))

students = tuple(students)

results = []
count = 0
s1 = s2 = s3 = s4 = 0

for roll, name, marks in students:

    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    if all(m >= 40 for m in marks):
        count += 1

    s1 += marks[0]
    s2 += marks[1]
    s3 += marks[2]
    s4 += marks[3]

    results.append((name, percentage, grade))

    print("\nName:", name)
    print("Total:", total)
    print("Percentage:", percentage)
    print("Grade:", grade)

topper = max(results, key=lambda x: x[1])
lowest = min(results, key=lambda x: x[1])

print("\nTopper:", topper[0])
print("Lowest Scorer:", lowest[0])

print("\nSubject Averages:")
print("Subject 1:", s1/n)
print("Subject 2:", s2/n)
print("Subject 3:", s3/n)
print("Subject 4:", s4/n)

print("Students passing all subjects:", count)

ranked = sorted(results, key=lambda x: x[1], reverse=True)

ranked_tuple = tuple(x[0] for x in ranked)

print("\nStudent Ranking:")
for i, student in enumerate(ranked, 1):
    print(i, student[0], student[1])

print("Ranked Tuple:", ranked_tuple)