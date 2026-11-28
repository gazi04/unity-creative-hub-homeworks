grades = [85, 42, 91, 67, 100, 35, 78, 50, 49, 92]

print(f"The total number of students is {len(grades)}")

print(f"The biggest grade is {max(grades)}")
print(f"The smallest grade is {min(grades)}")

sum = 0
passed = []
not_passed = []
more_than_90 = 0
for g in grades:
    if g > 50:
        passed.append(g)
    else:
        not_passed.append(g)

    if g > 90:
        more_than_90 += 1
    sum += g

percentange_of_passed_students = len(passed) / len(grades) * 100
print(f"The average of the grades is {sum / len(grades)}")
print(f"{percentange_of_passed_students}% students passed")
print(f"{more_than_90} students have more than 90 points")

grades.sort(reverse=True)
print(grades[:3])
