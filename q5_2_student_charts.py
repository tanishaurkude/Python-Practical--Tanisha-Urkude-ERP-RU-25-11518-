# Name: Tanisha Urkude
# Roll No: RU-25-11518
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.2 - Multi-Chart Student Performance Report
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(42)
subjects = ["Python", "Maths", "Physics", "English", "DBMS"]
n = 24
df = pd.DataFrame(rng.integers(30, 100, size=(n, 5)), columns=subjects)
df.insert(0, "Student", [f"Student_{i + 1:02d}" for i in range(n)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5


def grade(p):
    return "A" if p >= 80 else "B" if p >= 65 else "C" if p >= 50 else "D" if p >= 40 else "F"


df["Grade"] = df["Percentage"].apply(grade)
avgs = df[subjects].mean()
print(df.head(), "\n")
print("Subject averages:\n", avgs.round(2), "\n")
print("Grade distribution:\n", df["Grade"].value_counts())

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#6c5ce7", "#00b894", "#fdcb6e", "#e17055", "#0984e3"]
bars = ax.bar(subjects, avgs.values, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}",
            ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("bar_chart.png", dpi=300)
plt.close(fig)

# (b) Pie chart
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
explode = [0.1 if v == counts.max() else 0 for v in counts.values]
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", explode=explode,
       shadow=True, startangle=90, colors=["#00b894", "#0984e3", "#fdcb6e", "#e17055", "#d63031"][:len(counts)])
ax.set_title("Grade Distribution")
ax.legend(counts.index, title="Grade", loc="lower right")
fig.savefig("pie_chart.png", dpi=300)
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#6c5ce7", edgecolor="white", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label="Mean")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(alpha=0.4)
ax.legend()
fig.tight_layout()
fig.savefig("histogram.png", dpi=300)
plt.close(fig)
print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
