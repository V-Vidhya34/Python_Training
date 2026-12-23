def coin_change(coins, amount):
    coins.sort(reverse=True)
    result = []

    for coin in coins:
        while amount >= coin:
            amount -= coin
            result.append(coin)

    if amount != 0:
        return "Exact amount cannot be formed"

    return result


coins = [1, 2, 5, 10, 20, 50]
amount = 87

result = coin_change(coins, amount)

print("Coins:", result)
print("Total coins:", len(result))