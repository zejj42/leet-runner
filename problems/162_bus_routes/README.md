# 815. Bus Routes

<span class="badge hard">Hard</span> <span class="where">graph · Beyond 75 · XIX · Summit</span>

<https://leetcode.com/problems/bus-routes/>

Each list `routes[i]` names the stops of one bus, which drives round them in that order over and over. So a bus with `[1,5,7]` goes `1, 5, 7, 1, 5, 7` and so on.

You stand at stop `source`, not yet on a bus, and want to get to stop `target`, travelling only by bus. Return the smallest number of buses you need to ride, or `-1` if you cannot get there.

**Example 1:**

> **Input:** `routes = [[1,2,7],[3,6,7]], source = 1, target = 6`  
> **Output:** `2`  
> **Explanation:** Ride the first bus to stop 7, then the second one to stop 6.  

**Example 2:**

> **Input:** `routes = [[7,12],[4,5,15],[6],[15,19],[9,12,13]], source = 15, target = 12`  
> **Output:** `-1`  

**Constraints:**

 - `1 <= routes.length <= 500`
 - `1 <= routes[i].length <= 10^5`
 - All the values of `routes[i]` are **unique**.
 - `sum(routes[i].length) <= 10^5`
 - `0 <= routes[i][j] < 10^6`
 - `0 <= source, target < 10^6`
