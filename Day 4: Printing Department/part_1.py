from typing import List


def load_grid(path: str = "input.txt") -> List[List[str]]:
    with open(path) as f:
        return [list(line.strip()) for line in f]


def count_rollers(grid: List[List[str]]) -> int:
    if not grid:
        return 0

    height = len(grid)
    width = len(grid[0])
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1),
    ]

    total = 0
    for i in range(height):
        for j in range(width):
            if grid[i][j] != "@":
                continue

            adjacent = 0
            for di, dj in directions:
                ni, nj = i + di, j + dj
                if 0 <= ni < height and 0 <= nj < width and grid[ni][nj] == "@":
                    adjacent += 1

            if adjacent < 4:
                total += 1

    return total


def main() -> None:
    grid = load_grid()
    print(count_rollers(grid))


if __name__ == "__main__":
    main()

