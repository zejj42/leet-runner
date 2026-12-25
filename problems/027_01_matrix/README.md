# 542. 01 Matrix

<span class="badge medium">Medium</span> <span class="where">graph · First 75 · III · Stepping Up</span>

<https://leetcode.com/problems/01-matrix/>

You get an `m x n` grid `mat` that holds only zeros and ones, with at least one zero.

For every cell, find how many steps it is from the closest `0`, where one step goes up, down, left or right. A cell holding `0` is at distance `0`.

Return a grid of the same shape filled with these distances.

**Example 1:**

> **Input:** `mat = [[0,0,0],[0,1,0],[0,0,0]]`  
> **Output:** `[[0,0,0],[0,1,0],[0,0,0]]`  

**Example 2:**

> **Input:** `mat = [[0,0,0],[0,1,0],[1,1,1]]`  
> **Output:** `[[0,0,0],[0,1,0],[1,2,1]]`  

**Constraints:**

 - `m == mat.length`
 - `n == mat[i].length`
 - `1 <= m, n <= 10^4`
 - `1 <= m * n <= 10^4`
 - `mat[i][j]` is either `0` or `1`.
 - There is at least one `0` in `mat`.
