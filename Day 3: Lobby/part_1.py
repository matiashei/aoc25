voltages = []

with open("input.txt") as f:
    for line in f:
        current = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        for x in range(len(line)):
            for i in range(len(current)):
                if str(current[i]) < line[x] and x < len(line)-i:
                    current[i] = line[x]
                    break
        voltages.append(int(str(current[0]) + str(current[1]) + str(current[2]) + str(current[3]) + str(current[4]) + str(current[5]) + str(current[6]) + str(current[7]) + str(current[8]) + str(current[9]) + str(current[10]) + str(current[11])))
print(sum(voltages))
