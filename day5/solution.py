from collections.abc import Callable


def get_parsed_input(file_input):
    def get_button_function(button: str) -> Callable[[int], int]:
        match button:
            case _ if "bksp" in button:
                return lambda x: x // 10
            case _ if "oct" in button:
                return lambda x: int(oct(x)[2:])
            case _ if "->" in button:
                return lambda x: int(str(x).replace(button[1], button[4]))
            case _ if "/" in button:
                return lambda x: int(x) // int(button[2])
            case _ if "*" in button:
                return lambda x: int(x) * int(button[2])
            case _:
                return lambda x: int(button[1]) if x == 0 else 10 * x + int(button[1])

    return [
        get_button_function(b)
        for b in next(str(line) for line in file_input).split(" ")
    ]


def task1(button_functions: list[Callable[[int], int]]) -> int:
    result = set()

    def backtrack(remain: int, current: int):
        if remain == 0:
            result.add(current)
            return
        backtrack(remain - 1, current)
        for bf in button_functions:
            backtrack(remain - 1, bf(current))

    backtrack(3, 0)

    return sum(result)


def task2(button_functions: list[Callable[[int], int]]) -> int:
    result = {0}

    while True:
        next_set = result.copy()
        for i in result:
            for bf in button_functions:
                next_num = bf(i)
                if next_num >= 10000 or next_num in next_set:
                    continue
                next_set.add(next_num)
        if len(next_set) == len(result):
            break
        result = next_set

    return sum(result)


def solution(file_input):
    print("--- Day 5: Rhythmic Factory ---")
    button_functions = get_parsed_input(file_input)
    print("Task 1:", task1(button_functions))
    print("Task 2:", task2(button_functions))
