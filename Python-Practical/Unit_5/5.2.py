# multi-chart student performance Report

import pandas as pd
import matplotlib.pyplot as plt

# Create student data
data = {
    'Name': ['A','B','C','D','E','F','G','H','I','J',
             'K','L','M','N','O','P','Q','R','S','T',
             'U','V','W','X','Y'],

    'Maths': [85,70,90,60,45,78,88,55,92,65,
              72,80,40,95,68,75,82,50,89,62,
              77,84,58,93,69],

    'Science': [80,75,85,65,50,82,90,60,88,70,
                78,85,45,92,72,80,86,55,91,68,
                79,89,62,94,74],

    'English': [75,80,88,70,55,85,92,65,90,72,
                82,87,48,95,76,84,89,60,93,71,
                83,91,68,96,78],

    'Computer': [90,85,95,75,60,88,92,70,96,78,
                 86,91,55,98,80,89,94,65,97,76,
                 87,93,72,99,82],

    'Social': [80,78,90,68,52,84,89,62,91,74,
               81,88,47,94,75,83,87,58,92,70,
               85,90,65,95,79]
}

df = pd.DataFrame(data)

# Calculate subject averages
subjects = ['Maths','Science','English','Computer','Social']

averages = df[subjects].mean()

# Calculate total marks
df['Total'] = df[subjects].sum(axis=1)

# Calculate percentage
df['Percentage'] = df['Total'] / 5

# Grade calculation
def grade(p):
    if p >= 90:
        return 'A'
    elif p >= 75:
        return 'B'
    elif p >= 60:
        return 'C'
    elif p >= 40:
        return 'D'
    else:
        return 'F'

df['Grade'] = df['Percentage'].apply(grade)

print("Student Performance:")
print(df)

print("\nSubject Averages:")
print(averages)

# 1. Bar Chart
plt.figure(figsize=(9,5))

averages.plot(kind='bar', color='skyblue',
              edgecolor='black')

plt.title('Average Marks per Subject')
plt.xlabel('Subjects')
plt.ylabel('Average Marks')
plt.grid(axis='y')

for i, value in enumerate(averages):
    plt.text(i, value + 1, round(value, 2),
             ha='center')

plt.tight_layout()
plt.savefig('bar_chart.png', dpi=300)
plt.show()

# 2. Pie Chart
grade_counts = df['Grade'].value_counts()

plt.figure(figsize=(7,7))

plt.pie(grade_counts,
        labels=grade_counts.index,
        autopct='%1.1f%%',
        explode=[0.1] + [0]*(len(grade_counts)-1),
        startangle=90)

plt.title('Grade Distribution')
plt.legend(title='Grades')
plt.savefig('pie_chart.png', dpi=300)
plt.show()

# 3. Histogram
plt.figure(figsize=(8,5))

plt.hist(df['Percentage'], bins=6,
         edgecolor='black')

plt.title('Student Percentage Distribution')
plt.xlabel('Percentage')
plt.ylabel('Number of Students')
plt.grid(axis='y')

plt.savefig('histogram.png', dpi=300)
plt.show()

print("\nAll Three Charts Saved Successfully!")