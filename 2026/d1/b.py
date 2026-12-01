def solve():
    count = {}

    with open("2026/d1/input.txt") as f:
        lines = f.read().splitlines()

    for line in lines:
        num = int(line)
        count.setdefault(num, 0)
        count[num] += 1

    sorted_count = sorted(count.items(), key=lambda x: x[1], reverse=False)

    print(sorted_count[0][0] * sorted_count[1][0] * sorted_count[2][0])
