import copy
from itertools import product


def get_parsed_input(file_input) -> list[list[str]]:
    grid = []
    for l in file_input:
        grid.append(list(l))
    return grid


# based on the neighbours, which tile types can be placed
def get_candidates(grid: list[list[str]], i: int, j: int) -> set[str]:
    candidates = set("FJL7-|")
    if i == 0 or grid[i - 1][j] in "#JL-":
        candidates = candidates - set("JL|")
    if i == len(grid) - 1 or grid[i + 1][j] in "#F7-":
        candidates = candidates - set("F7|")
    if j == 0 or grid[i][j - 1] in "#|7J":
        candidates = candidates - set("-J7")
    if j == len(grid[0]) - 1 or grid[i][j + 1] in "#|FL":
        candidates = candidates - set("-FL")
    if i > 0 and grid[i - 1][j] in "|F7":
        candidates = candidates - set("F7-")
    if i < len(grid) - 1 and grid[i + 1][j] in "|LJ":
        candidates = candidates - set("-LJ")
    if j > 0 and grid[i][j - 1] in "-FL":
        candidates = candidates - set("|FL")
    if j < len(grid[0]) - 1 and grid[i][j + 1] in "-7J":
        candidates = candidates - set("|7J")
    return candidates


# validates and places tiles if there is only one candidate
def resolve_grid(grid: list[list[str]]) -> bool:
    while True:
        copy_grid = copy.deepcopy(grid)
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] != ".":
                    continue
                candidates = get_candidates(grid, i, j)
                if len(candidates) == 0:
                    return False
                if len(candidates) == 1:
                    grid[i][j] = next(iter(candidates))
        if copy_grid == grid:
            break
    return True


def calculate_cost(grid: list[list[str]]) -> int:
    cost_map = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    return sum(
        sum(
            cost_map.get(grid[i][j], 0) * (1 + i + j * 1000)
            for j in range(len(grid[0]))
        )
        for i in range(len(grid))
    )


def task1(grid: list[list[str]]) -> int:
    resolve_grid(grid)
    return calculate_cost(grid)


def task2(grid: list[list[str]]) -> int:
    n, m = len(grid), len(grid[0])
    non_blocks = sum(grid[i][j] != "#" for i, j in product(range(n), range(m)))

    # check if there are any loops which do not cover the whole grid
    def check_loops() -> bool:
        visited = set()

        def next_dir(dir: tuple[int, int], tile: str) -> tuple[int, int]:
            if dir == (0, 1):
                assert tile in "7J-"
                match tile:
                    case "7":
                        return (1, 0)
                    case "J":
                        return (-1, 0)
                    case "-":
                        return (0, 1)
            elif dir == (1, 0):
                assert tile in "|LJ"
                match tile:
                    case "|":
                        return (1, 0)
                    case "L":
                        return (0, 1)
                    case "J":
                        return (0, -1)
            elif dir == (-1, 0):
                assert tile in "|7F"
                match tile:
                    case "|":
                        return (-1, 0)
                    case "7":
                        return (0, -1)
                    case "F":
                        return (0, 1)
            elif dir == (0, -1):
                assert tile in "FL-"
                match tile:
                    case "-":
                        return (0, -1)
                    case "F":
                        return (1, 0)
                    case "L":
                        return (-1, 0)
            return (0, 0)

        # return 1 if a complete loop was found
        # return 0 if a suboptimal loop was found
        # return 2 if current loop is incomplete
        def dfs(
            x: int,
            y: int,
            dir: tuple[int, int],
        ) -> int:
            count = 1
            dir = next_dir(dir, grid[x][y])
            visited.add((x, y))
            ci, cj = x + dir[0], y + dir[1]
            while ci != x or cj != y:
                if grid[ci][cj] == "." or (ci, cj) in visited:
                    return 2
                visited.add((ci, cj))
                dir = next_dir(dir, grid[ci][cj])
                ci, cj = ci + dir[0], cj + dir[1]
                count += 1
            return 1 if count == non_blocks else 0

        for i, j in product(range(n), range(m)):
            if grid[i][j] == "." or grid[i][j] == "#" or (i, j) in visited:
                continue
            starting_dir = (
                (-1, 0)
                if grid[i][j] in "F7|"
                else ((0, 1) if grid[i][j] in "-J" else (0, -1))
            )
            match dfs(i, j, starting_dir):
                case 1:
                    return True
                case 0:
                    return False
        return True

    def backtrack() -> bool:
        revert_grid = copy.deepcopy(grid)

        def revert():
            for i in range(n):
                for j in range(m):
                    grid[i][j] = revert_grid[i][j]

        for i in range(n):
            for j in range(m):
                if grid[i][j] != ".":
                    continue
                for c in get_candidates(grid, i, j):
                    grid[i][j] = c
                    if resolve_grid(grid) and check_loops() and backtrack():
                        return True
                    else:
                        revert()
                return False
        return True

    backtrack()
    return calculate_cost(grid)


def solution(file_input):
    print("--- Day 9: Peaceful Parlor ---")
    grid = get_parsed_input(file_input)
    print("Task 1:", task1(grid))
    print("Task 2:", task2(grid))
