def greedy(coins, amount):
    # Sort coins descendingly
    coins.sort(reverse=True)

    result = []
    remaining = amount
    
    for coin in coins:
        while remaining >= coin:
            remaining -= coin
            result.append(coin)
    
    if remaining != 0:
        print("No possible solution")
        return -1
    
    return result

def brute_force(coins, amount):
    # Base cases
    if amount == 0:
        return 0
    if amount < 0:
        return float('inf')  # invalid path
    
    # Try each coin
    min_coins = float('inf')

    for coin in coins:
        res = brute_force(coins, amount - coin)
        if res != float('inf'):
            min_coins = min(min_coins, 1 + res)

    return min_coins


import random

def stochastic(coins, amount):
    result = []
    while amount > 0:
        # Filter only usable coins
        valid = [c for c in coins if c <= amount]
        if not valid:
            # Cannot continue, no coin fits the remaining amount
            break
        coin = random.choice(valid)
        amount -= coin
        result.append(coin)
    return result

def trial(coins, amount, n_trials):
    best = None
    best_len = float('inf')

    for _ in range(n_trials):
        result = stochastic(coins, amount)
        # check if result is valid and better
        if sum(result) == amount and len(result) < best_len:
            best = result
            best_len = len(result)

    return best