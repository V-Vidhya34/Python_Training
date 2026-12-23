def sliding_window(attendance, k):
    n = len(attendance)

    if k <= 0 or k > n:
        return None

    window_sum = 0

    for i in range(k):
        window_sum += attendance[i]

    max_sum = window_sum
    averages = [window_sum / k]

    for i in range(k, n):
        window_sum = window_sum + attendance[i] - attendance[i-k]

        averages.append(window_sum / k)

        if window_sum > max_sum:
            max_sum = window_sum

    return max_sum, averages


attendance = [80, 90, 70, 85, 95, 75, 100]
k = 3

result = sliding_window(attendance, k)

if result is None:
    print("Invalid window size")
else:
    max_sum, averages = result

    print("Maximum Attendance Total:", max_sum)

    print("Window Averages:")
    for index, avg in enumerate(averages):
        print(f"Days {index+1}-{index+k}: {avg:.2f}%")