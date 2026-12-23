graph = {
    "Python Basics": ["Advanced Python"],
    "Advanced Python": ["Machine Learning"],
    "SQL Basics": ["Data Analytics"],
    "Machine Learning": [],
    "Data Analytics": []
}

print("Connected courses:")
print(graph["Python Basics"])

courses = list(graph.keys())

matrix = []

for i in range(len(courses)):
    row = []
    for j in range(len(courses)):
        row.append(0)
    matrix.append(row)

for i in range(len(courses)):
    for neighbour in graph[courses[i]]:
        j = courses.index(neighbour)
        matrix[i][j] = 1

print("\nAll courses:")
for course in courses:
    print(course)

print("\nAdjacency Matrix:")
for row in matrix:
    print(row)