import matplotlib.pyplot as plt
import numpy as np

semesters = ["Sem 3", "Sem 4", "Sem 5", "Sem 6", "Sem 7"]
gpa = [7.82, 6.83, 6.81, 7.65, 7.08]

cgpa_progression = np.cumsum(gpa) / np.arange(1, len(gpa) + 1)

plt.figure(figsize=(11,7))

plt.bar(semesters, gpa)
plt.plot(semesters, cgpa_progression, marker='o')

plt.title("Academic Performance Progression\nSemester GPA & CGPA Trend")
plt.xlabel("Semester")
plt.ylabel("GPA")

plt.ylim(0, 10)
plt.grid(axis='y', linestyle='--', alpha=0.4)

plt.figtext(
    0.5, -0.02,
    "Abhishek Arjun | B.Tech IT (After Diploma) | Lovely Professional University | Final CGPA: 7.23",
    ha="center", fontsize=9
)

plt.tight_layout()
plt.savefig("gpa_plot.png", dpi=300, bbox_inches="tight")
plt.show()
