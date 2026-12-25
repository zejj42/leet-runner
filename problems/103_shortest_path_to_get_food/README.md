# 1730. Shortest Path to Get Food

<span class="badge medium">Medium</span> <span class="where">graph · Beyond 75 · XI · Stepping Up Again</span>

<https://leetcode.com/problems/shortest-path-to-get-food/>

You are hungry, and `grid` is a map of where you are. Each of its cells holds one character:

 - `'*'` is where you stand. There is exactly one.
 - `'#'` is food. There may be several, or none.
 - `'O'` is free space, which you can walk through.
 - `'X'` is a wall, which you cannot.

One step takes you to the next cell up, down, left or right, if it is not a wall.

Return the smallest number of steps that takes you to some food, or `-1` if you cannot reach any.

**Example 1:**

> **Input:** `grid = [["X","X","X","X","X","X"],["X","*","O","O","O","X"],["X","O","O","#","O","X"],["X","X","X","X","X","X"]]`  
> **Output:** `3`  
> **Explanation:** Two steps to the right and one down.  

**Example 2:**

> **Input:** `grid = [["X","X","X","X","X"],["X","*","X","O","X"],["X","O","X","#","X"],["X","X","X","X","X"]]`  
> **Output:** `-1`  
> **Explanation:** A wall stands between you and the food.  

**Example 3:**

> **Input:** `grid = [["X","X","X","X","X","X","X","X"],["X","*","O","X","O","#","O","X"],["X","O","O","X","O","O","X","X"],["X","O","O","O","O","#","O","X"],["X","X","X","X","X","X","X","X"]]`  
> **Output:** `6`  
> **Explanation:** There are three pieces of food, and the closest one is six steps away.  

**Constraints:**

 - `1 <= m, n <= 200`, where `m` is the number of rows and `n` of columns.
 - `grid[row][col]` is `'*'`, `'X'`, `'O'` or `'#'`.
 - `grid` holds exactly one `'*'`.
