from collections import deque

graph = {
    "Python": ["Java", "SQL"],
    "Java": ["Machine Learning"],
    "SQL": ["Data Analytics"],
    "Machine Learning": ["Deep Learning"],
    "Data Analytics": ["Deep Learning"],
    "Deep Learning": []
}


def find_path(graph, start, target):
    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == target:
            return path

        for neighbour in graph[current]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(path + [neighbour])

    return None


result = find_path(graph, "Python", "Machine Learning")

print("Path:", result)