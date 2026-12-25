# 221. Maximal Square

<span class="badge medium">Medium</span> <span class="where">dp · Beyond 75 · XIV · Deeper Still</span>

<https://leetcode.com/problems/maximal-square/>

You get an `m x n` grid, `matrix`, whose cells hold the characters `'0'` and `'1'`.

Find the biggest square block of cells that are all `'1'`, and return its **area**.

**Example 1:**

> **Input:** `matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]`  
> **Output:** `4`  

**Example 2:**

> **Input:** `matrix = [["0","1"],["1","0"]]`  
> **Output:** `1`  

**Example 3:**

> **Input:** `matrix = [["0"]]`  
> **Output:** `0`  

**Constraints:**

 - `m == matrix.length`
 - `n == matrix[i].length`
 - `1 <= m, n <= 300`
 - `matrix[i][j]` is `'0'` or `'1'`.
