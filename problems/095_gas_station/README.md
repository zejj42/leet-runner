# 134. Gas Station

<span class="badge medium">Medium</span> <span class="where">array · Beyond 75 · X · Firmer Ground</span>

<https://leetcode.com/problems/gas-station/>

There are `n` fuel stops placed around a loop. Stop `i` gives you `gas[i]` units of fuel, and driving from it to the following stop uses `cost[i]` units. After the last stop comes the first one again.

Your tank has no size limit and is empty when you begin at a stop of your choice. You may only drive in the forward direction.

Return the index of the stop from which you can get all the way around the loop without ever running short, or `-1` if there is none. When such a stop exists, it is **guaranteed** to be the only one.

**Example 1:**

> **Input:** `gas = [1,2,3,4,5], cost = [3,4,5,1,2]`  
> **Output:** `3`  
> **Explanation:** From index `3` the tank never drops below zero on the whole loop.  

**Example 2:**

> **Input:** `gas = [2,3,4], cost = [3,4,3]`  
> **Output:** `-1`  
> **Explanation:** The loop needs more fuel than all the stops give.  

**Constraints:**

 - `n == gas.length == cost.length`
 - `1 <= n <= 10^5`
 - `0 <= gas[i], cost[i] <= 10^4`
 - The input is generated such that the answer is unique.
