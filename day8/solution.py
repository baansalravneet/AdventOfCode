def get_parsed_input(file_input) -> tuple[str, int, int]:
    seed, start, length = file_input
    return seed.split(" ")[1], int(start.split(" ")[2]), int(length.split(" ")[2])


def task1(seed: str, start: int, length: int) -> str:
    step = 1
    while len(seed) < start + length - 1:
        seed += seed[step - 1 : step - 1 + step][::-1]
        step += 1
    return seed[start - 1 : start - 1 + length]


def task2(seed: str, start: int, length: int) -> str:
    def get_group_num(idx: int) -> int:
        low, high = 0, 10**14
        answer = -1
        while low <= high:
            mid = (low + high) >> 1
            if len(seed) + (mid**2 + mid) // 2 >= idx + 1:
                answer = mid
                high = mid - 1
            else:
                low = mid + 1
        return answer

    def get_group(idx: int) -> tuple[int, int]:
        gn = get_group_num(idx)
        start_idx = len(seed) + (gn**2 - gn) // 2
        return (start_idx, start_idx + gn - 1)

    def get_char(idx: int) -> str:
        if idx < len(seed):
            return seed[idx]
        g_start, g_end = get_group(idx)
        return get_char(g_end * 2 - g_start - idx)

    return "".join(get_char(i) for i in range(start - 1, start + length - 1))


def solution(file_input):
    print("--- Day 8: Word Pass ---")
    seed, start, length = get_parsed_input(file_input)
    print("Task 1:", task1(seed, start, length))
    print("Task 2:", task2(seed, start + 100000000000000, length))
