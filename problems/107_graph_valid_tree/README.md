# 261. Graph Valid Tree

<span class="badge medium">Medium</span> <span class="where">graph · Beyond 75 · XII · Building Higher</span>

<https://leetcode.com/problems/graph-valid-tree/>

A graph has `n` nodes, numbered from `0` to `n - 1`. Each entry `[a, b]` of `edges` joins nodes `a` and `b`, in both directions.

Return `true` if the graph is a tree, which means that it is all in one piece and has no cycle. Otherwise return `false`.

**Example 1:**

> **Input:** `n = 5, edges = [[0,1],[0,2],[0,3],[1,4]]`  
> **Output:** `true`  

**Example 2:**

> **Input:** `n = 5, edges = [[0,1],[1,2],[2,3],[1,3],[1,4]]`  
> **Output:** `false`  
> **Explanation:** Nodes 1, 2 and 3 form a cycle.  

**Constraints:**

 - `1 <= n <= 2000`
 - `0 <= edges.length <= 5000`
 - `edges[i].length == 2`
 - `0 <= a, b < n`
 - `a != b`
 - No edge is listed twice, not even the other way round.
