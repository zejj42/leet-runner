# 322. Coin Change

<span class="badge medium">Medium</span> <span class="where">dp · First 75 · IV · Building Blocks</span>

<https://leetcode.com/problems/coin-change/>

`coins` lists the values of the coins you have, and you have as many of each as you like. `amount` is a sum to pay.

Return the smallest number of coins that add up to exactly `amount`. Return `-1` when no selection of coins adds up to it.

**Example 1:**

> **Input:** `coins = [1,2,5], amount = 11`  
> **Output:** `3`  
> **Explanation:** `5 + 5 + 1` uses three coins.  

**Example 2:**

> **Input:** `coins = [2], amount = 3`  
> **Output:** `-1`  

**Example 3:**

> **Input:** `coins = [1], amount = 0`  
> **Output:** `0`  

**Constraints:**

 - `1 <= coins.length <= 12`
 - `1 <= coins[i] <= 2^31 - 1`
 - `0 <= amount <= 10^4`
