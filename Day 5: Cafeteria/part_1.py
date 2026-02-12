from sympy import false


ranges = []
numbers = []
counter = 0

with open("input.txt") as f:
    inside_first = True
    for line in f:
        line = line.rstrip("\n")
        if line == "":
            inside_first = False
            continue
        if inside_first:
            ranges.append(line)
        else:
            numbers.append(line)

for n in numbers:
    for r in ranges:
        start, end = r.split("-")
        start = int(start)
        end = int(end)
        number = int(n)
        if start <= number <= end:
            counter += 1
            break
print(counter)
