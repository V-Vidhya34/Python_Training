numbers = [10, 20, 30, 40, 50, 60, 70]
target = 90

left = 0
right = len(numbers) - 1

while left < right:
    total = numbers[left] + numbers[right]

    if total == target:
        print("Pair found:", numbers[left], "+", numbers[right], "=", target)
        print("Indices:", left, "and", right)
        break

    elif total < target:
        left += 1

    else:
        right -= 1
else:
    print("No pair found")