import pandas as pd
import matplotlib.pyplot as plt

# Student Data
data = {
    'StudentID': [1, 2, 3, 4, 5, 6, 7, 8],
    'Department': ['IT', 'CSE', 'IT', 'ECE', 'CSE', 'IT', 'ECE', 'CSE'],
    'StudyHours': [2, 4, 3, 1, 5, 4, 2, 6],
    'Attendance': [75, 90, 82, 60, 95, 88, 70, 98],
    'AssignmentScore': [65, 85, 75, 50, 92, 80, 62, 96],
    'Marks': [58, 82, 70, 45, 90, 78, 55, 94]
}

df = pd.DataFrame(data)

# Histogram of Marks
plt.figure(figsize=(6, 4))
plt.hist(df['Marks'], bins=5, edgecolor='black')
plt.title('Distribution of Student Marks')
plt.xlabel('Marks')
plt.ylabel('Students')
plt.show()

# Average Marks by Department
print(df.groupby('Department')['Marks'].mean())