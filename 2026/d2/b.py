def solve():
    pattern = "roygbv"
    indexes = {c: i for i, c in enumerate(pattern)}

    with open("2026/d2/input.txt") as f:
        line = f.read()

    sorted_line = sorted(line, key=lambda c: -indexes[c] % len(pattern))

    distance = 0
    previous_index = 0
    for c in sorted_line:
        distance += (indexes[c] - previous_index - 1) % len(pattern) + 1
        previous_index = indexes[c]

    print(distance)
