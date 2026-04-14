import sys


def find_best_trade_days(prices: list[int]) -> tuple[int, int]:
    if len(prices) < 2:
        return 0, 0

    min_price = prices[0]
    min_day = 1
    best_profit = 0
    buy_day = 0
    sell_day = 0

    for day in range(2, len(prices) + 1):
        price = prices[day - 1]
        profit = price - min_price

        if profit > best_profit:
            best_profit = profit
            buy_day = min_day
            sell_day = day

        if price < min_price:
            min_price = price
            min_day = day

    return buy_day, sell_day


def main() -> None:
    n_line = sys.stdin.buffer.readline().decode().strip()
    prices_line = sys.stdin.buffer.readline().decode().strip()

    if not n_line or not prices_line:
        print("0,0")
        return

    n = int(n_line)
    prices = [int(part.strip()) for part in prices_line.split(",") if part.strip()]

    if len(prices) != n:
        prices = prices[:n]

    buy_day, sell_day = find_best_trade_days(prices)
    print(f"{buy_day},{sell_day}")


if __name__ == "__main__":
    main()
