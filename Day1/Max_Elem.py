def find_max(numbers, n):
    if n == 1:
        return numbers[0]

    maximum = find_max(numbers, n - 1)

    if numbers[n - 1] > maximum:
        return numbers[n - 1]

    return maximum


numbers = [10, 45, 23, 89, 12, 67]

print("Maximum:", find_max(numbers, len(numbers)))