def read_maze(filename):
    with open(filename, 'r') as file:
        maze = [list(line.strip()) for line in file]

    start = None
    goal = None
    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if cell == 'S':
                start = (y, x)
            elif cell == 'G':
                goal = (y, x)

    return maze, start, goal


def print_maze(maze):
    for row in maze:
        print(''.join(row))


maze, start, goal = read_maze("maze.txt")
print_maze(maze)
print("Start:", start)
print("Goal:", goal)


from collections import deque
import time

def bfs(maze, start, goal):
    queue = deque([start])
    visited = set()
    came_from = {}
    visited.add(start)

    while queue:
        current = queue.popleft()

        if current == goal:
            break

        y, x = current
        for dy, dx in [(-1,0),(1,0),(0,-1),(0,1)]:
            ny, nx = y+dy, x+dx
            neighbor = (ny, nx)

            if (0 <= ny < len(maze)) and (0 <= nx < len(maze[0])) and maze[ny][nx] != '#' and neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                came_from[neighbor] = current

    # Reconstruct path
    path = []
    node = goal
    while node != start:
        path.append(node)
        node = came_from.get(node)
        if node is None:
            return [], len(visited)
    path.append(start)
    path.reverse()
    return path, len(visited)



def dfs(maze, start, goal):
    stack = [start]
    visited = set()
    came_from = {}
    visited.add(start)

    while stack:
        current = stack.pop()

        if current == goal:
            break

        y, x = current
        for dy, dx in [(-1,0),(1,0),(0,-1),(0,1)]:
            ny, nx = y+dy, x+dx
            neighbor = (ny, nx)

            if (0 <= ny < len(maze)) and (0 <= nx < len(maze[0])) and maze[ny][nx] != '#' and neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)
                came_from[neighbor] = current

    path = []
    node = goal
    while node != start:
        path.append(node)
        node = came_from.get(node)
        if node is None:
            return [], len(visited)
    path.append(start)
    path.reverse()
    return path, len(visited)




import heapq

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star(maze, start, goal):
    open_list = []
    heapq.heappush(open_list, (0 + manhattan(start, goal), 0, start))
    came_from = {}
    cost_so_far = {start: 0}
    visited = set()

    while open_list:
        _, cost, current = heapq.heappop(open_list)

        if current == goal:
            break

        visited.add(current)

        y, x = current
        for dy, dx in [(-1,0),(1,0),(0,-1),(0,1)]:
            ny, nx = y + dy, x + dx
            neighbor = (ny, nx)

            if (0 <= ny < len(maze)) and (0 <= nx < len(maze[0])) and maze[ny][nx] != '#':
                new_cost = cost_so_far[current] + 1

                if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                    cost_so_far[neighbor] = new_cost
                    priority = new_cost + manhattan(neighbor, goal)
                    heapq.heappush(open_list, (priority, new_cost, neighbor))
                    came_from[neighbor] = current

    path = []
    node = goal
    while node != start:
        path.append(node)
        node = came_from.get(node)
        if node is None:
            return [], len(visited)
    path.append(start)
    path.reverse()
    return path, len(visited)



import time

def compare_algorithms():
    maze, start, goal = read_maze("maze.txt")

    print("\n--- Breadth-First Search ---")
    t1 = time.time()
    path_bfs, visited_bfs = bfs(maze, start, goal)
    t2 = time.time()

    print("Steps:", len(path_bfs))
    print("Visited Nodes:", visited_bfs)
    print("Time:", t2 - t1)

    print("\n--- Depth-First Search ---")
    t1 = time.time()
    path_dfs, visited_dfs = dfs(maze, start, goal)
    t2 = time.time()

    print("Steps:", len(path_dfs))
    print("Visited Nodes:", visited_dfs)
    print("Time:", t2 - t1)

    print("\n--- A* Search ---")
    t1 = time.time()
    path_astar, visited_astar = a_star(maze, start, goal)
    t2 = time.time()

    print("Steps:", len(path_astar))
    print("Visited Nodes:", visited_astar)
    print("Time:", t2 - t1)

compare_algorithms()

