# 1197. Minimum Knight Moves

<span class="badge medium">Medium</span> <span class="where">graph · Beyond 75 · XIV · Deeper Still</span>

<https://leetcode.com/problems/minimum-knight-moves/>

A knight stands on square `[0, 0]` of a chessboard that goes on forever in every direction, so squares may have negative coordinates.

A knight's move goes two squares along one axis and one square along the other, which gives it eight moves from any square.

Return the smallest number of moves that brings the knight to square `[x, y]`. Every square can be reached.

**Example 1:**

> **Input:** `x = 2, y = 1`  
> **Output:** `1`  
> **Explanation:** A single move leads there.  

**Example 2:**

> **Input:** `x = 5, y = 5`  
> **Output:** `4`  
> **Explanation:** One way: [2,1], [4,2], [3,4], [5,5].  

**Constraints:**

 - `-300 <= x, y <= 300`
 - `0 <= |x| + |y| <= 300`
