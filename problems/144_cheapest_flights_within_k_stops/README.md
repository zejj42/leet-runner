# 787. Cheapest Flights Within K Stops

<span class="badge medium">Medium</span> <span class="where">graph · Beyond 75 · XVI · Closing the Mediums</span>

<https://leetcode.com/problems/cheapest-flights-within-k-stops/>

There are `n` cities, numbered from `0` to `n - 1`. Each entry `flights[i] = [from_i, to_i, price_i]` is a one-way flight from `from_i` to `to_i` that costs `price_i`.

Return the lowest total price of getting from city `src` to city `dst` while stopping in at most `k` cities on the way. If that cannot be done, return `-1`.

**Example 1:**

> **Input:** `n = 4, flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src = 0, dst = 3, k = 1`  
> **Output:** `700`  
> **Explanation:** `0 -> 1 -> 3` costs `700`. The cheaper `0 -> 1 -> 2 -> 3` has two stops.  

**Example 2:**

> **Input:** `n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 1`  
> **Output:** `200`  
> **Explanation:** `0 -> 1 -> 2` has one stop.  

**Example 3:**

> **Input:** `n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 0`  
> **Output:** `500`  
> **Explanation:** Only the direct flight is allowed.  

**Constraints:**

 - `2 <= n <= 100`
 - `0 <= flights.length <= (n * (n - 1) / 2)`
 - `flights[i].length == 3`
 - `0 <= from_i, to_i < n`
 - `from_i != to_i`
 - `1 <= price_i <= 10^4`
 - No two flights go from the same city to the same city.
 - `0 <= src, dst, k < n`
 - `src != dst`
