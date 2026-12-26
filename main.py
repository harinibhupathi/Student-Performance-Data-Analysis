
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import requests

# Student dataset
data = {
    'Name': ['Anu', 'Ravi', 'Priya', 'Kiran', 'Sita',
             'Arjun', 'Meena', 'Rahul', 'Divya', 'Vijay'],
    'Maths': [85, 70, 95, 60, 88, 76, 92, 55, 81, 67],
    'Science': [90, 75, 92, 65, 85, 80, 94, 58, 87, 72],
    'English': [80, 78, 89, 70, 90, 75, 88, 60, 85, 68],
    'Attendance': [95, 80, 98, 70, 92, 85, 96, 65, 90, 75],
    'Study_Hours': [5, 3, 6, 2, 5, 4, 7, 2, 5, 3]
}

df = pd.DataFrame(data)

# Data cleaning
df = df.drop_duplicates()

# Data analysis
subjects = ['Maths', 'Science', 'English']

df['Total'] = df[subjects].sum(axis=1)
df['Average'] = df[subjects].mean(axis=1)

df['Result'] = np.where(
    (df[subjects] >= 50).all(axis=1),
    'Pass', 'Fail'
)

print("STUDENT PERFORMANCE REPORT")
print(df)

print("\nClass Average:", df['Average'].mean())

print("\nClass Topper:")
print(df.loc[df['Average'].idxmax()])

# Visualization
plt.figure(figsize=(10, 5))
sns.barplot(data=df, x='Name', y='Average')
plt.title("Student Performance Analysis")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("student_performance.png")
plt.show()

# REST API integration
url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)

if response.status_code == 200:
    api_df = pd.DataFrame(response.json())
    print("\nAPI Data Retrieved Successfully!")
    print(api_df.head())
    api_df.to_csv("api_posts.csv", index=False)
else:
    print("API request failed!")

# Export student report
df.to_csv("final_student_report.csv", index=False)

print("\nProject completed successfully!")
