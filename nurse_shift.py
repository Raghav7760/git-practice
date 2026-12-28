import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    d = int(data[1])
    shifts = data[2 : 2 + n]

    cycle = ["Day", "Night", "Off"]
    # On day 1, offset is 0; on day d, offset is (d - 1) % 3
    offset = (d - 1) % 3

    result = []
    for shift in shifts:
        idx = (cycle.index(shift) + offset) % 3
        result.append(cycle[idx])

    print(" ".join(result))


main()