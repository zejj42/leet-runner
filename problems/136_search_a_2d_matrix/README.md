# 74. Search a 2D Matrix

<span class="badge medium">Medium</span> <span class="where">binarySearch · Beyond 75 · XV · Filling In</span>

<https://leetcode.com/problems/search-a-2d-matrix/>

You get a grid of integers, `matrix`, with `m` rows and `n` columns, and an integer `target`. The grid is ordered like this:

 - Along each row the values never go down.
 - Each row starts with a value larger than the one that ends the row above.

Return `true` when `target` appears somewhere in the grid, and `false` when it does not.

The running time of your solution must grow only with the logarithm of `m * n`.

**Example 1:**

> **Input:** `matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3`  
> **Output:** `true`  

**Example 2:**

> **Input:** `matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13`  
> **Output:** `false`  

**Constraints:**

 - `m == matrix.length`
 - `n == matrix[i].length`
 - `1 <= m, n <= 100`
 - `-10^4 <= matrix[i][j], target <= 10^4`
