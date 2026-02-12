counter = 1
matrix = []

with open("input.txt") as f:
    lines = f.readlines()
    for line in lines:
        matrix.append([str(x) for x in line.strip()])

for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        if matrix[i][j] == "^" or matrix[i][j] == "S":
            for k in range(i, len(matrix)):
                if matrix[k][j+1] != "^":
                    matrix[k][j+1] = "|"
                else:
                    break
            for k in range(i, len(matrix)):
                if matrix[k][j-1] != "^":
                    matrix[k][j-1] = "|"
                else:
                    break

for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        if matrix[i][j] == "^" and matrix[i-1][j] == "|":
            counter += 1


print(counter)