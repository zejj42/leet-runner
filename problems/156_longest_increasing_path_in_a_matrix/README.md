# 329. Longest Increasing Path in a Matrix

<span class="badge hard">Hard</span> <span class="where">graph · Beyond 75 · XVIII · Heavy Lifting</span>

<https://leetcode.com/problems/longest-increasing-path-in-a-matrix/>

You get an `m x n` grid of integers, `matrix`. A path starts at any cell and moves one cell at a time up, down, left or right. It may not move diagonally or leave the grid, and every cell it enters must hold a **strictly larger** value than the cell it came from.

Return the number of cells on the longest such path.

**Example 1:**

> **Input:** `matrix = [[9,9,4],[6,6,8],[2,1,1]]`  
> **Output:** `4`  
> **Explanation:** The path `1, 2, 6, 9`.  

**Example 2:**

> **Input:** `matrix = [[3,4,5],[3,2,6],[2,2,1]]`  
> **Output:** `4`  
> **Explanation:** The path `3, 4, 5, 6`.  

**Example 3:**

> **Input:** `matrix = [[1]]`  
> **Output:** `1`  

**Constraints:**

 - `m == matrix.length`
 - `n == matrix[i].length`
 - `1 <= m, n <= 200`
 - `0 <= matrix[i][j] <= 2^31 - 1`
