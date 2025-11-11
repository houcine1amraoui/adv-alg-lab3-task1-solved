from utils import greedy, trial, brute_force

coins = [1, 3, 4, 7]
amount = 7

print(greedy(coins, amount))
print(brute_force(coins, amount))
print(trial(coins, amount, 5000))