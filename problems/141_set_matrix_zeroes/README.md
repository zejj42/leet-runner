# 73. Set Matrix Zeroes

<span class="badge medium">Medium</span> <span class="where">matrix · Beyond 75 · XV · Filling In</span>

<https://leetcode.com/problems/set-matrix-zeroes/>

You get a grid of integers, `matrix`, with `m` rows and `n` columns. For every cell that holds `0` at the start, fill its whole row and its whole column with zeros.

Change `matrix` itself and return nothing.

**Example 1:**

> **Input:** `matrix = [[1,1,1],[1,0,1],[1,1,1]]`  
> **Output:** `[[1,0,1],[0,0,0],[1,0,1]]`  

**Example 2:**

> **Input:** `matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]`  
> **Output:** `[[0,0,0,0],[0,4,5,0],[0,3,1,0]]`  

**Constraints:**

 - `m == matrix.length`
 - `n == matrix[0].length`
 - `1 <= m, n <= 200`
 - `-2^31 <= matrix[i][j] <= 2^31 - 1`
