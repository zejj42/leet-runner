# 417. Pacific Atlantic Water Flow

<span class="badge medium">Medium</span> <span class="where">graph · Beyond 75 · XI · Stepping Up Again</span>

<https://leetcode.com/problems/pacific-atlantic-water-flow/>

An island is an `m x n` grid, and `heights[r][c]` is the height of the cell in row `r`, column `c`. The Pacific Ocean lies along the top and left sides, the Atlantic Ocean along the bottom and right sides.

Rain water moves from a cell to a neighbour above, below, left or right when that neighbour is no higher than the cell it leaves. From a cell on a side of the island it can also run into the ocean on that side.

Return every cell `[r, c]` whose water can reach **both** oceans. The cells may be listed in any order.

**Example 1:**

> **Input:** `heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]`  
> **Output:** `[[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]`  

**Example 2:**

> **Input:** `heights = [[1]]`  
> **Output:** `[[0,0]]`  
> **Explanation:** The single cell touches both oceans.  

**Constraints:**

 - `m == heights.length`
 - `n == heights[r].length`
 - `1 <= m, n <= 200`
 - `0 <= heights[r][c] <= 10^5`
