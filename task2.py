import sys


def largest_square_side(rows: int, cols: int, values: list[int]) -> int:
    dp = [0] * (cols + 1)
    best = 0
    index = 0

    for _ in range(rows):
        prev_diag = 0
        for col in range(1, cols + 1):
            current = values[index]
            index += 1

            top = dp[col]
            left = dp[col - 1]

            if current == 1:
                dp[col] = min(top, left, prev_diag) + 1
                if dp[col] > best:
                    best = dp[col]
            else:
                dp[col] = 0

            prev_diag = top

    return best


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if len(data) < 2:
        print(0)
        return

    rows, cols = data[0], data[1]
    values = data[2:]
    print(largest_square_side(rows, cols, values))


if __name__ == "__main__":
    main()
