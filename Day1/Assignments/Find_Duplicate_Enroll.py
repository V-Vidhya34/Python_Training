def find_duplicates(enrollments):
    count = {}

    for enrollment in enrollments:
        count[enrollment] = count.get(enrollment, 0) + 1

    duplicates = []

    for enrollment, frequency in count.items():
        if frequency > 1:
            duplicates.append(enrollment)

    return duplicates


enrollments = [
    (101, "Python"),
    (102, "Java"),
    (103, "Python"),
    (101, "Python"),
    (104, "SQL"),
    (102, "Java")
]

print("Duplicate Enrollments:")
print(find_duplicates(enrollments))