# 994. Rotting Oranges

<span class="badge medium">Medium</span> <span class="where">graph · First 75 · IV · Building Blocks</span>

<https://leetcode.com/problems/rotting-oranges/>

An `m x n` box is described by `grid`. A cell holds `0` if it is empty, `1` if it has a fresh orange and `2` if it has a rotten one.

Each minute, every fresh orange directly above, below, left or right of a rotten orange turns rotten too.

Return the number of minutes until no fresh orange is left. If some orange stays fresh forever, return `-1`.

**Example 1:**

> **Input:** `grid = [[2,1,1],[1,1,0],[0,1,1]]`  
> **Output:** `4`  

**Example 2:**

> **Input:** `grid = [[2,1,1],[0,1,1],[1,0,1]]`  
> **Output:** `-1`  
> **Explanation:** The orange at row 2, column 0 has no orange beside it that could spoil it.  

**Example 3:**

> **Input:** `grid = [[0,2]]`  
> **Output:** `0`  
> **Explanation:** There is no fresh orange to begin with.  

**Constraints:**

 - `m == grid.length`
 - `n == grid[i].length`
 - `1 <= m, n <= 10`
 - `grid[i][j]` is `0`, `1` or `2`.
