# 121. Best Time to Buy and Sell Stock

<span class="badge easy">Easy</span> <span class="where">array · First 75 · I · Warm-Up</span>

<https://leetcode.com/problems/best-time-to-buy-and-sell-stock/>

The list `prices` holds the price of one share day by day: `prices[i]` is its price on day `i`.

You may buy one share once and sell it once, on a later day than the purchase. Return the largest profit possible. If no such trade makes money, return `0`.

**Example 1:**

> **Input:** `prices = [7,1,5,3,6,4]`  
> **Output:** `5`  
> **Explanation:** Buy at 1 on the second day and sell at 6 on the fifth.  

**Example 2:**

> **Input:** `prices = [7,6,4,3,1]`  
> **Output:** `0`  
> **Explanation:** The price only falls, so no trade is made.  

**Constraints:**

 - `1 <= prices.length <= 10^5`
 - `0 <= prices[i] <= 10^4`
