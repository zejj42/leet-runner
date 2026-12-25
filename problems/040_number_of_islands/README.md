# 200. Number of Islands

<span class="badge medium">Medium</span> <span class="where">graph · First 75 · IV · Building Blocks</span>

<https://leetcode.com/problems/number-of-islands/>

A map is given as an `m x n` grid. Each cell is the character `'1'` for land or `'0'` for water.

Land cells that share a side belong to the same island; touching at a corner does not count. Everything outside the grid is water.

Return how many islands the map shows.

**Example 1:**

> **Input:** `grid = [["1","1","1","1","0"],["1","1","0","1","0"],["1","1","0","0","0"],["0","0","0","0","0"]]`  
> **Output:** `1`  

**Example 2:**

> **Input:** `grid = [["1","1","0","0","0"],["1","1","0","0","0"],["0","0","1","0","0"],["0","0","0","1","1"]]`  
> **Output:** `3`  

**Constraints:**

 - `m == grid.length`
 - `n == grid[i].length`
 - `1 <= m, n <= 300`
 - `grid[i][j]` is `'0'` or `'1'`.
