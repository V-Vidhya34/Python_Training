def find_duplicates(enrollments):
    seen = set()
    duplicates = set()

    for enrollment in enrollments:
        if enrollment in seen:
            duplicates.add(enrollment)
        else:
            seen.add(enrollment)

    return list(duplicates)


enrollments = [
    (101, "Python"),
    (102, "Java"),
    (103, "Python"),
    (101, "Python"),
    (104, "SQL"),
    (102, "Java")
]

print("Duplicate enrollments:")
print(find_duplicates(enrollments))


learner_ids = [101, 102, 103, 101, 104, 102, 105]

seen = set()
duplicate = set()

for learner_id in learner_ids:
    if learner_id in seen:
        duplicate.add(learner_id)
    else:
        seen.add(learner_id)

print("Duplicate learner IDs:", sorted(duplicate))