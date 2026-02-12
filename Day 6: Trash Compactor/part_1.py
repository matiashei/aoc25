import re

from numpy import number

numbers = []
operators = []
total = 0

with open("input.txt") as f:
    lines = f.readlines()

operators = re.findall(r"[+*]", lines[-1])

for line in lines[:-1]:
    nums = re.findall(r"\d+", line)
    numbers.append(list(map(int, nums)))

for i in range(len(operators)):
    current = 0
    if operators[i] == "+":
        for j in range(len(numbers)):
            current += numbers[j][i]
    elif operators[i] == "*":
        current = numbers[0][i]
        for j in range(1, len(numbers)):
            current *= numbers[j][i]
    total += current
print(total)