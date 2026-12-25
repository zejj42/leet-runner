# 733. Flood Fill

<span class="badge easy">Easy</span> <span class="where">graph · First 75 · I · Warm-Up</span>

<https://leetcode.com/problems/flood-fill/>

A picture is an `m x n` grid of integers called `image`, one colour number per pixel. You also get a starting pixel at row `sr`, column `sc`, and a new `color`.

Repaint the starting pixel with `color`, together with every pixel that can be reached from it by stepping up, down, left or right through pixels of the colour the starting pixel had at first. All other pixels stay as they are.

Return the picture after repainting.

**Example 1:**

> **Input:** `image = [[1,1,1],[1,1,0],[1,0,1]], sr = 1, sc = 1, color = 2`  
> **Output:** `[[2,2,2],[2,2,0],[2,0,1]]`  
> **Explanation:** The `1` in the bottom right corner touches the repainted area only diagonally, so it keeps its colour.  

**Example 2:**

> **Input:** `image = [[0,0,0],[0,0,0]], sr = 0, sc = 0, color = 0`  
> **Output:** `[[0,0,0],[0,0,0]]`  
> **Explanation:** The new colour is the old one, so nothing looks different.  

**Constraints:**

 - `m == image.length`
 - `n == image[i].length`
 - `1 <= m, n <= 50`
 - `0 <= image[i][j], color < 2^16`
 - `0 <= sr < m`
 - `0 <= sc < n`
