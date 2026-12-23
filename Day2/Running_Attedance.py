def running_attendance(attendance):
    total = 0
    result = []

    for number in attendance:
        total += number
        result.append(total)

    return result


daily_attendance = [20, 18, 22, 19, 21]

print("Daily attendance:", daily_attendance)
print("Running attendance:", running_attendance(daily_attendance))