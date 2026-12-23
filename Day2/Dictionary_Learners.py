learners = {
    101: "Amit",
    102: "Neha",
    103: "Raj",
    104: "Priya"
}

print("Learners:", learners)

learner_id = 103

if learner_id in learners:
    print("Learner found:", learners[learner_id])
else:
    print("Learner not found")


learner_id = 103

if learner_id in learners:
    learners[learner_id] = "Rahul"
    print("Name updated successfully")

print("Updated learners:", learners)


learner_ids = [101, 102, 103, 102, 104, 101, 105]

seen = set()
duplicates = set()

for learner_id in learner_ids:
    if learner_id in seen:
        duplicates.add(learner_id)
    else:
        seen.add(learner_id)

print("Duplicate learner IDs:", sorted(duplicates))