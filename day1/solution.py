from collections import Counter
import math

def get_parsed_input(file_input):
    return [int(line) for line in file_input]

def task1(freq) -> int:
    return math.prod(k[0] for k in freq.most_common(3))

def task2(freq) -> int:
    return math.prod(k[0] for k in freq.most_common()[:-4:-1])

def solution(file_input):
    print("--- Day 1: Dusty Shed ---")
    input = Counter(get_parsed_input(file_input))
    print("Task 1:", task1(input))
    print("Task 2:", task2(input))
