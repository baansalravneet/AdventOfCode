from collections import Counter

def get_parsed_input(file_input):
    return [str(line) for line in file_input]

def task1(program: str) -> int:
    idx_map = { "r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5 }
    current = "r"
    distance = 0
    for c in program:
        diff = idx_map[c] - idx_map[current]
        distance += diff + 6 * (diff <= 0)
        current = c
    return distance

def task2(program: str) -> int:
    freq = Counter(program)
    reduce = distance = 0
    for c in "rvbgyo":
        if freq[c]:
            distance += 6 * freq[c] - reduce
            reduce = 1
        else:
            reduce += 1
    return distance

def solution(file_input):
    print("--- Day 2: Fulminating Farmland ---")
    program = get_parsed_input(file_input)[0]
    print("Task 1:", task1(program))
    print("Task 2:", task2(program))
