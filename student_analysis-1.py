import numpy as np

data = np.array([
    [85, 78, 92],
    [70, 65, 80],
    [90, 88, 95],
    [30, 72, 68],
    [75, 85, 78]
])

print("Shape:", data.shape)
print("Total elements:", data.size)
print("Dimensions:", data.ndim)

avg = np.mean(data, axis=0)
print("Average per subject:", avg)

min_val = np.min(data, axis=0)
print("Minimum per subject:", min_val)

max_val = np.max(data, axis=0)
print("Maximum per subject:", max_val)

total_student = np.sum(data, axis=1)
print("Total marks per student:", total_student)

avg_student = np.mean(data, axis=1)
print("Average marks per student:", avg_student)

top_student_index = np.argmax(total_student)
print("Top student index:", top_student_index)

fail = data < 45
print("Failed subjects:")
print(fail)

grade = np.where(avg >= 90, "A",
         np.where(avg >= 60, "B",
         np.where(avg >= 45, "C", "F")))

print("Grades per subject:", grade)
