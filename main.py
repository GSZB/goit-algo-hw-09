from greedy import find_coins_greedy
from dynamic import find_min_coins
import time

amount = 113

start = time.time()
greedy_result = find_coins_greedy(amount)
greedy_time = time.time() - start

start = time.time()
dynamic_result = find_min_coins(amount)
dynamic_time = time.time() - start

print("Amount:", amount)
print("Greedy result:", greedy_result)
print("Dynamic result:", dynamic_result)
print("Greedy time:", greedy_time)
print("Dynamic time:", dynamic_time)
