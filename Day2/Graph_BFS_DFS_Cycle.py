from collections import deque

graph = {
    "Python": ["Java", "SQL"],
    "Java": ["Machine Learning"],
    "SQL": ["Data Analytics"],
    "Machine Learning": ["Deep Learning"],
    "Data Analytics": ["Deep Learning"],
    "Deep Learning": []
}


def bfs(graph, start):
    visited = set()
    queue = deque([start])

    while queue:
        course = queue.popleft()

        if course not in visited:
            print(course, end=" ")
            visited.add(course)

            for neighbour in graph[course]:
                if neighbour not in visited:
                    queue.append(neighbour)


def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()

    if start not in visited:
        print(start, end=" ")
        visited.add(start)

        for neighbour in graph[start]:
            dfs(graph, neighbour, visited)


def has_cycle(graph):
    visited = set()
    rec_stack = set()

    def check(course):
        visited.add(course)
        rec_stack.add(course)

        for neighbour in graph[course]:
            if neighbour not in visited:
                if check(neighbour):
                    return True
            elif neighbour in rec_stack:
                return True

        rec_stack.remove(course)
        return False

    for course in graph:
        if course not in visited:
            if check(course):
                return True

    return False


print("BFS:")
bfs(graph, "Python")

print("\nDFS:")
dfs(graph, "Python")

print("\nCycle exists:", has_cycle(graph))