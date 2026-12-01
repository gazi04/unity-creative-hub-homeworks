print("----- Employee Attendance Analyzer -----")

attendance = [22, 18, 15, 22, 10, 20, 19, 25, -2, 21, 14, 22]

work_days = 22
total_present_days = 0
valid_records = []
invalid_records = []
total_present_days = 0
total_absences = 0
attendance_percentages = []
perfect_attendance_count = 0
many_absences_count = 0


for days_present in attendance:
    if days_present < 0 or days_present > work_days:
        invalid_records.append(days_present)
    else:
        valid_records.append(days_present)


print("Total number of records:", len(attendance))
print(f"Valid records {len(valid_records)}: {valid_records}")
print(f"Invalid records {len(invalid_records)}: {invalid_records}")


for days_present in valid_records:
    absences = work_days - days_present

    total_present_days += days_present
    total_absences += absences
    attendance_percentages.append(round((days_present / work_days * 100), 2))

    if absences == 0:
        perfect_attendance_count += 1
    if absences > 5:
        many_absences_count += 1

average_attendance = total_present_days / len(valid_records)
overall_attendance_percentage = (
    total_present_days / (work_days * len(valid_records)) * 100
)

print("Average attendance:", average_attendance)
print("Number of employees with no absence:", perfect_attendance_count)
print("Number of employees with more than 5 absence:", many_absences_count)
print("Total absence:", total_absences)
print(f"Overall attendance: {overall_attendance_percentage:.2f}")
print("Individual attendance list:", attendance_percentages)
