import math
from collections import deque
from heapq import heappop, heappush
from itertools import product


def get_parsed_input(file_input) -> list[list[list[str]]]:
    grids = []
    current_grid = []
    for line in file_input:
        if line == "":
            grids.append(current_grid.copy())
            current_grid = []
        else:
            current_grid.append(line)
    grids.append(current_grid.copy())
    return grids


def task1(grids: list[list[list[str]]]) -> int:
    def bfs(grid: list[list[str]]):
        n, m = len(grid), len(grid[0])
        bfs_q = deque()
        for i in range(n):
            for j in range(m):
                if grid[i][j] == "@":
                    bfs_q.append((i, j, 0))
        visited = set()
        count = 0
        while bfs_q:
            x, y, steps = bfs_q.popleft()
            if (x, y) in visited:
                continue
            if grid[x][y] == "S":
                count += steps
            visited.add((x, y))
            for nx, ny in ((x + 1, y), (x, y + 1), (x, y - 1), (x - 1, y)):
                if nx < 0 or nx >= n or ny < 0 or ny >= m or grid[nx][ny] == "#":
                    continue
                if (nx, ny) in visited:
                    continue
                bfs_q.append((nx, ny, steps + 1))
        return count

    return math.prod(bfs(grid) for grid in grids)


def task2(grids: list[list[list[str]]]) -> int:
    def search(grid: list[list[str]]) -> int:
        n, m = len(grid), len(grid[0])
        robots = tuple(
            (i, j) for i, j in product(range(n), range(m)) if grid[i][j] == "@"
        )
        shelters = tuple(
            (i, j) for i, j in product(range(n), range(m)) if grid[i][j] == "S"
        )

        def heuristic(robot_positions: tuple[tuple[int, int], ...]) -> int:
            return max(
                abs(s[0] - r[0]) + abs(s[1] - r[1])
                for s, r in zip(shelters, robot_positions)
            )

        heap = [(heuristic(robots), 0, robots)]
        visited = set()
        max_heap_size = 0
        while heap:
            max_heap_size = max(max_heap_size, len(heap))
            _, cost, current_pos = heappop(heap)
            if all(grid[i][j] == "S" for i, j in current_pos):
                return cost
            if tuple(sorted(current_pos)) in visited:
                continue
            visited.add(tuple(sorted(current_pos)))
            for nx, ny in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                next_pos = tuple(
                    (x + nx, y + ny) if grid[x + nx][y + ny] != "#" else (x, y)
                    for x, y in current_pos
                )
                if tuple(sorted(next_pos)) in visited:
                    continue
                heappush(heap, (cost + 1 + heuristic(next_pos), cost + 1, next_pos))
        return 0

    return math.prod(search(grid) for grid in grids)


def solution(file_input):
    print("--- Day 10: Icy Expanse ---")
    grids = get_parsed_input(file_input)
    print("Task 1:", task1(grids))
    print("Task 2:", task2(grids))
