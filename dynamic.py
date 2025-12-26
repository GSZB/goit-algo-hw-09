COINS = [50, 25, 10, 5, 2, 1]

def find_min_coins(amount):
    # dp[i] = minimum number of coins to make amount i
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    # Store last coin used for reconstruction
    prev_coin = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in COINS:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                prev_coin[i] = coin

    # Reconstruct result
    result = {}
    current = amount
    while current > 0:
        coin = prev_coin[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return result
