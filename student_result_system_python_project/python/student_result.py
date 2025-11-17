import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# for Load data
df = pd.read_csv("python\student_results.csv") 
print("📚 Student Data:\n", df)

# Calculate total and average marks
subjects = ["Math", "Science", "English", "Computer"]
df["Total"] = np.sum(df[subjects], axis=1)
df["Average"] = np.mean(df[subjects], axis=1)

#  Assign grades
def get_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    else:
        return "C"

df["Grade"] = df["Average"].apply(get_grade)

# Find best and weakest subjects for each student
df["Best_Subject"] = df[subjects].idxmax(axis=1)
df["Weakest_Subject"] = df[subjects].idxmin(axis=1)

#  Display processed data
print("\n✅ Final Results with Insights:\n", df)

#  Find topper
topper = df.loc[df["Average"].idxmax()]
print(f"\n🏆 Topper: {topper['Name']} ({topper['Average']:.2f}%) - Grade {topper['Grade']}")

#  Subject-wise averages (overall performance)
subject_avg = df[subjects].mean()
print("\n📊 Subject-wise Average Marks:\n", subject_avg)

best_subject_overall = subject_avg.idxmax()
weak_subject_overall = subject_avg.idxmin()

print(f"\n🌟 Best Performing Subject Overall: {best_subject_overall}")
print(f"⚠️ Weakest Subject Overall: {weak_subject_overall}")

# Visualization
plt.figure(figsize=(8,5))
plt.bar(df["Name"], df["Average"], color="skyblue")
plt.title("📈 Student Performance Chart")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.show()

