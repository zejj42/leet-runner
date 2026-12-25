# 323. Number of Connected Components in an Undirected Graph

<span class="badge medium">Medium</span> <span class="where">graph · Beyond 75 · XIV · Deeper Still</span>

<https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/>

A graph has `n` nodes, numbered from `0` to `n - 1`. Each entry `[a, b]` of `edges` joins nodes `a` and `b`, in both directions.

Two nodes belong to the same component when you can get from one to the other along edges. A node without edges is a component by itself.

Return how many components the graph has.

**Example 1:**

> **Input:** `n = 5, edges = [[0,1],[1,2],[3,4]]`  
> **Output:** `2`  
> **Explanation:** One holds nodes 0, 1 and 2, the other 3 and 4.  

**Example 2:**

> **Input:** `n = 5, edges = [[0,1],[1,2],[2,3],[3,4]]`  
> **Output:** `1`  

**Constraints:**

 - `1 <= n <= 2000`
 - `1 <= edges.length <= 5000`
 - `edges[i].length == 2`
 - `0 <= a <= b < n`
 - `a != b`
 - No edge is listed twice.
