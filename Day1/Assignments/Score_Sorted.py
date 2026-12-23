def sort_by_score(learners):
    result = learners.copy()

    result.sort(key=lambda learner: learner["score"], reverse=True)

    return result


learners = [
    {"id": 101, "name": "Amit", "score": 75},
    {"id": 102, "name": "Neha", "score": 92},
    {"id": 103, "name": "Raj", "score": 68},
    {"id": 104, "name": "Priya", "score": 85},
    {"id": 105, "name": "Karan", "score": 92}
]

sorted_learners = sort_by_score(learners)

print("Learners Sorted by Score:")

for learner in sorted_learners:
    print(learner["name"], "-", learner["score"])

print("\nOriginal List:")
for learner in learners:
    print(learner["name"], "-", learner["score"])