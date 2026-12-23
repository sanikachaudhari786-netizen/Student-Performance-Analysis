import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Folder where this script is saved
folder = Path(__file__).parent

# Load cleaned dataset
df = pd.read_csv(folder / "cleaned_student_data.csv")

# 1. Basic information
print("Dataset Shape:", df.shape)
print("\nDataset Information:")
df.info()

# 2. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 3. Grade distribution
print("\nGrade Distribution:")
print(df["average_grade"].describe())

plt.figure(figsize=(8, 5))
plt.hist(df["average_grade"], bins=10, edgecolor="black")
plt.title("Distribution of Student Grades")
plt.xlabel("Average Grade")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig(folder / "grade_distribution.png")
plt.show()

# 4. Study time vs average grade
study_analysis = df.groupby("studytime")["average_grade"].mean()
print("\nAverage Grade by Study Time:")
print(study_analysis)

plt.figure(figsize=(8, 5))
study_analysis.plot(kind="bar", title="Study Time vs Average Grade")
plt.xlabel("Study Time")
plt.ylabel("Average Grade")
plt.tight_layout()
plt.savefig(folder / "study_time_analysis.png")
plt.show()

# 5. Previous failures vs average grade
failure_analysis = df.groupby("failures")["average_grade"].mean()
print("\nAverage Grade by Previous Failures:")
print(failure_analysis)

plt.figure(figsize=(8, 5))
failure_analysis.plot(kind="bar", title="Previous Failures vs Average Grade")
plt.xlabel("Previous Failures")
plt.ylabel("Average Grade")
plt.tight_layout()
plt.savefig(folder / "failure_analysis.png")
plt.show()

# 6. Absences vs average grade
plt.figure(figsize=(8, 5))
plt.scatter(df["absences"], df["average_grade"])
plt.title("Absences vs Average Grade")
plt.xlabel("Absences")
plt.ylabel("Average Grade")
plt.tight_layout()
plt.savefig(folder / "absence_analysis.png")
plt.show()