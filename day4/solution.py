def get_parsed_input(file_input):
    return [str(line) for line in file_input]


def required_length(b: str) -> int:
    def valid(l: int) -> bool:
        for i in range(l):
            chars = (b[x] for x in range(i, len(b), l) if b[x] != "?")
            first = next(chars, None)
            if not all(first == c for c in chars):
                return False
        return True

    for i in range(1, len(b)):
        if valid(i):
            return i
    return len(b)


def task1(input: list[str]) -> int:
    return sum(required_length(b) for b in input)


def task2(input: list[str]) -> int:
    return required_length("".join(s for s in input))


def solution(file_input):
    print("--- Day 4: Perilous Pier ---")
    input = get_parsed_input(file_input)
    print("Task 1:", task1(input))
    print("Task 2:", task2(input))
