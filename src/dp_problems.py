"""Dynamic programming practice problems.

The main idea I am practising here: when a problem repeats the same
smaller sub-problems many times, store those answers instead of
calculating them again and again.
"""


def fibonacci_memo(n):
    """Fibonacci with memoisation (top-down DP)."""
    if n < 0:
        raise ValueError("n must not be negative")
    cache = {0: 0, 1: 1}

    def fib(k):
        if k not in cache:
            cache[k] = fib(k - 1) + fib(k - 2)
        return cache[k]

    return fib(n)


def fibonacci_tabulation(n):
    """Fibonacci with tabulation (bottom-up DP).

    I only keep the last two values, so this uses O(1) extra space.
    """
    if n < 0:
        raise ValueError("n must not be negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def coin_change(coins, amount):
    """Minimum number of coins needed to make `amount`.

    Returns -1 if the amount cannot be made. Assumes an unlimited
    supply of each coin, which is the usual version of this problem.
    """
    if amount < 0:
        raise ValueError("amount must not be negative")
    # dp[x] = fewest coins to make amount x. Start with "impossible".
    impossible = amount + 1
    dp = [impossible] * (amount + 1)
    dp[0] = 0
    for current in range(1, amount + 1):
        for coin in coins:
            if coin <= current:
                dp[current] = min(dp[current], dp[current - coin] + 1)
    return dp[amount] if dp[amount] != impossible else -1


def longest_common_subsequence(first, second):
    """Length of the longest common subsequence of two strings.

    A subsequence keeps the order of characters but they do not need
    to be next to each other. Example: "abcde" and "ace" -> 3.
    """
    # dp[i][j] = answer for first[:i] and second[:j]
    dp = [[0] * (len(second) + 1) for _ in range(len(first) + 1)]
    for i in range(1, len(first) + 1):
        for j in range(1, len(second) + 1):
            if first[i - 1] == second[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[len(first)][len(second)]


def knapsack_01(weights, values, capacity):
    """0/1 knapsack: best total value within `capacity` weight.

    Each item can be taken once or not at all (that is the "0/1" part).
    """
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")
    if capacity < 0:
        raise ValueError("capacity must not be negative")
    # dp[w] = best value using total weight at most w so far.
    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        # Go backwards so each item is used only once. If I went
        # forwards, the same item could be picked again and again.
        for current in range(capacity, weight - 1, -1):
            dp[current] = max(dp[current], dp[current - weight] + value)
    return dp[capacity]
