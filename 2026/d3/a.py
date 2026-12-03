def solve():
    with open("2026/d3/input.txt") as f:
        lines = f.read().splitlines()

    squares = 0
    for y in range(len(lines)):
        for x1 in range(len(lines[y])):
            if lines[y][x1] != "#":
                continue

            for x2 in range(x1 + 1, len(lines[y])):
                if lines[y][x2] == "#":
                    space_between = x2 - x1
                    y_to_check = y + space_between
                    if 0 <= y_to_check < len(lines) and lines[y_to_check][x1] == "#" and lines[y_to_check][x2] == "#":
                        squares += 1

    print(squares)
