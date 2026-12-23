def find_top_two(learners):
    sorted_list = sorted(
        learners,
        key=lambda learner: learner["score"],
        reverse=True
    )

    return sorted_list[:2]


learners = [
    {"id": 101, "name": "Amit", "score": 75},
    {"id": 102, "name": "Neha", "score": 92},
    {"id": 103, "name": "Raj", "score": 68},
    {"id": 104, "name": "Priya", "score": 85},
    {"id": 105, "name": "Karan", "score": 88}
]

result = find_top_two(learners)

for learner in result:
    print(learner)