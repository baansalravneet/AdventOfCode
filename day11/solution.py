import re

INS1 = r"acc = acc \+ (-?\d+)( if acc ([<|>]) (-?\d+))?"
INS2 = r"acc = (-?\d+) - acc( if acc ([<|>]) (-?\d+))?"


def task1(lines: list[str]) -> int:
    value = 2026
    for line in lines:
        if match := re.search(INS1, line):
            val = int(match.group(1))
            base_function = lambda x, val=val: x + val
            if match.group(2) is not None:
                val = int(match.group(4))
                cover_function = (
                    (
                        lambda x, val=val, base_function=base_function: (
                            base_function(x) if x < val else x
                        )
                    )
                    if match.group(3) == "<"
                    else (
                        lambda x, val=val, base_function=base_function: (
                            base_function(x) if x > val else x
                        )
                    )
                )
                value = cover_function(value)
            else:
                value = base_function(value)
        elif match := re.search(INS2, line):
            val = int(match.group(1))
            base_function = lambda x, val=val: val - x
            if match.group(2) is not None:
                val = int(match.group(4))
                cover_function = (
                    (
                        lambda x, val=val, base_function=base_function: (
                            base_function(x) if x < val else x
                        )
                    )
                    if match.group(3) == "<"
                    else (
                        lambda x, val=val, base_function=base_function: (
                            base_function(x) if x > val else x
                        )
                    )
                )
                value = cover_function(value)
            else:
                value = base_function(value)
    return value


def task2(lines: list[str]) -> int:
    def remove_invalids(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
        return [i for i in intervals if i[0] <= i[1]]

    def sort_merge(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
        intervals.sort()
        new_intervals = [intervals[0]]
        for i in range(1, len(intervals)):
            if intervals[i][0] <= new_intervals[-1][1] + 1:
                new_intervals[-1] = (
                    new_intervals[-1][0],
                    max(new_intervals[-1][1], intervals[i][1]),
                )
            else:
                new_intervals.append(intervals[i])
        return new_intervals

    values = [(2026, 2026)]
    for i, line in enumerate(lines[::-1]):
        new_values = []
        if match := re.search(INS1, line):
            a = int(match.group(1))
            if match.group(2) is None:
                for v1, v2 in values:
                    new_values.append((v1 - a, v2 - a))
            else:
                val = int(match.group(4))
                domain_function = (
                    (lambda x, val=val: x < val)
                    if match.group(3) == "<"
                    else (lambda x, val=val: x > val)
                )
                for v1, v2 in values:
                    df1, df2 = domain_function(v1), domain_function(v2)
                    if not df1 and not df2:
                        new_values.append((v1, v2))
                    elif df1 and not df2:
                        new_values.append((val, v2))
                    elif not df1 and df2:
                        new_values.append((v1, val))
                    df1, df2 = domain_function(v1 - a), domain_function(v2 - a)
                    if df1 and df2:
                        new_values.append((v1 - a, v2 - a))
                    if df1 and not df2:
                        new_values.append((v1 - a, val - 1))
                    if not df1 and df2:
                        new_values.append((val + 1, v2 - a))
        elif match := re.search(INS2, line):
            a = int(match.group(1))
            if match.group(2) is None:
                for v1, v2 in values:
                    new_values.append((a - v2, a - v1))
            else:
                val = int(match.group(4))
                domain_function = (
                    (lambda x, val=val: x < val)
                    if match.group(3) == "<"
                    else (lambda x, val=val: x > val)
                )
                for v1, v2 in values:
                    df1, df2 = domain_function(v1), domain_function(v2)
                    if not df1 and not df2:
                        new_values.append((v1, v2))
                    elif df1 and not df2:
                        new_values.append((val, v2))
                    elif not df1 and df2:
                        new_values.append((v1, val))
                    df1, df2 = domain_function(a - v1), domain_function(a - v2)
                    if df1 and df2:
                        new_values.append((a - v2, a - v1))
                    elif df1 and not df2:
                        new_values.append((val + 1, a - v1))
                    elif not df1 and df2:
                        new_values.append((a - v2, val - 1))
        values = sort_merge(remove_invalids(new_values))
    return sum(i[1] - i[0] + 1 for i in values)


def solution(file_input):
    print("--- Day 11: Sprawling Warehouse ---")
    file = list(file_input)
    print("Task 1:", task1(file))
    print("Task 2:", task2(file))
