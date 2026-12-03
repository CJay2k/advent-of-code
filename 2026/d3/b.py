def solve():
    with open("2026/d3/input.txt") as f:
        lines = f.read().splitlines()

    squares = 0
    for y1 in range(len(lines)):
        for x1 in range(len(lines[y1])):
            if lines[y1][x1] != "#":
                continue

            for y2 in range(y1, len(lines)):
                for x2 in range(x1, len(lines[y1])):
                    if y1 == y2 and x1 == x2:
                        continue
                    if lines[y2][x2] != "#":
                        continue

                    diff_vector = (y2 - y1, x2 - x1)
                    y1_to_check = y1 + diff_vector[1]
                    x1_to_check = x1 - diff_vector[0]
                    if 0 > y1_to_check or y1_to_check >= len(lines) or 0 > x1_to_check or x1_to_check >= len(lines[y1_to_check]):
                        continue

                    y2_to_check = y2 + diff_vector[1]
                    x2_to_check = x2 - diff_vector[0]
                    if 0 > y2_to_check or y2_to_check >= len(lines) or 0 > x2_to_check or x2_to_check >= len(lines[y2_to_check]):
                        continue

                    if lines[y1_to_check][x1_to_check] == "#" and lines[y2_to_check][x2_to_check] == "#":
                        squares += 1
                        lines[y1] = lines[y1][:x1] + "." + lines[y1][x1 + 1:]

    print(squares)
