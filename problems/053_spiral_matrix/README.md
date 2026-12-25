# 54. Spiral Matrix

<span class="badge medium">Medium</span> <span class="where">matrix · First 75 · VI · Going Deeper</span>

<https://leetcode.com/problems/spiral-matrix/>

You get a grid of integers, `matrix`, with `m` rows and `n` columns. Return all of its values in spiral order.

The walk starts in the top left corner and heads right, then down, then left, then up, turning clockwise and moving inwards until every cell has been read once.

**Example 1:**

> **Input:** `matrix = [[1,2,3],[4,5,6],[7,8,9]]`  
> **Output:** `[1,2,3,6,9,8,7,4,5]`  

**Example 2:**

> **Input:** `matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]`  
> **Output:** `[1,2,3,4,8,12,11,10,9,5,6,7]`  

**Constraints:**

 - `m == matrix.length`
 - `n == matrix[i].length`
 - `1 <= m, n <= 10`
 - `-100 <= matrix[i][j] <= 100`
