# GoIT Algo Homework 09 — Coin Change Problem

## Problem Description
The task is to design a cash register system that determines the optimal way to give change using coins of denominations:
[50, 25, 10, 5, 2, 1].

Two approaches are implemented:
- Greedy algorithm
- Dynamic programming algorithm

---

## Greedy Algorithm (`find_coins_greedy`)
The greedy approach always selects the largest possible coin first.

### Characteristics:
- Very fast
- Time complexity: O(n), where n is the number of coin types
- Works correctly for canonical coin systems (like this one)

---

## Dynamic Programming Algorithm (`find_min_coins`)
The dynamic programming approach finds the minimum number of coins for every value up to the target amount.

### Characteristics:
- Guarantees the minimum number of coins
- Time complexity: O(amount × number_of_coins)
- Slower for large amounts

---

## Performance Comparison

| Algorithm | Time Complexity | Performance for Large Amounts |
|---------|----------------|-------------------------------|
| Greedy | O(n) | Very fast |
| Dynamic Programming | O(amount × n) | Slower |

---

## Conclusion
For large amounts, the greedy algorithm is more efficient due to its linear time complexity.
The dynamic programming approach is more reliable for arbitrary coin systems but has significantly worse performance for large inputs.

In this specific case, both algorithms produce the same result, but the greedy algorithm is preferred due to its speed.
