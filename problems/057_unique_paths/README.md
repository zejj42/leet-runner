# 62. Unique Paths

<span class="badge medium">Medium</span> <span class="where">dp · First 75 · VI · Going Deeper</span>

<https://leetcode.com/problems/unique-paths/>

A robot stands in the top-left cell of a grid with `m` rows and `n` columns. One move takes it a single cell to the right or a single cell down, never outside the grid.

Return the number of different routes from there to the bottom-right cell. The inputs are chosen so that this number is at most `2 * 10^9`.

**Example 1:**

> **Input:** `m = 3, n = 7`  
> **Output:** `28`  

**Example 2:**

> **Input:** `m = 3, n = 2`  
> **Output:** `3`  
> **Explanation:** Right, down, down; down, right, down; and down, down, right.  

**Constraints:**

 - `1 <= m, n <= 100`
