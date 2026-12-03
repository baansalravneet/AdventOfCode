def get_parsed_input(file_input):
    return [str(line) for line in file_input]


def task1(grid: list[str]) -> int:
    n, m = len(grid), len(grid[0])
    return sum(
        sum(
            sum(
                grid[i][j]
                == grid[i + l][j + l]
                == grid[i][j + l]
                == grid[i + l][j]
                == "#"
                for l in range(1, min(n - i, m - j))
            )
            for j in range(m)
        )
        for i in range(n)
    )


def task2(grid: list[str]) -> int:
    n, m = len(grid), len(grid[0])
    return sum(
        sum(
            sum(
                sum(
                    (
                        0 <= i + r < n
                        and 0 <= i + l < n
                        and 0 <= i + l - r < n
                        and 0 <= j - r < m
                        and 0 <= j + l - r < m
                        and 0 <= j + l - 2 * r < m
                    )
                    and (
                        grid[i + r][j + l - r]
                        == grid[i + l][j + l - 2 * r]
                        == grid[i + l - r][j - r]
                        == "#"
                    )
                    for r in range(l)
                )
                for l in range(1, min(n, m))
                if grid[i][j] == "#"
            )
            for j in range(m)
        )
        for i in range(n)
    )


def solution(file_input):
    print("--- Day 3: Foggy Forest ---")
    grid = get_parsed_input(file_input)
    print("Task 1:", task1(grid))
    print("Task 2:", task2(grid))
