def solve():
    pattern = "roygbv"
    indexes = {c: i for i, c in enumerate(pattern)}

    with open("2026/d2/input.txt") as f:
        line = f.read()

    distance = 0
    previous_index = 0
    for c in line:
        distance += (indexes[c] - previous_index - 1) % len(pattern) + 1
        previous_index = indexes[c]

    print(distance)

