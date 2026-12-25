# 36. Valid Sudoku

<span class="badge medium">Medium</span> <span class="where">matrix · Beyond 75 · X · Firmer Ground</span>

<https://leetcode.com/problems/valid-sudoku/>

You get a partly filled Sudoku `board` of `9` rows and `9` columns, where `"."` marks an empty cell. Decide whether the digits already on it break a rule:

 1. No row holds the same digit twice.
 2. No column holds the same digit twice.
 3. None of the nine `3 x 3` boxes that tile the board holds the same digit twice.

Return `true` when all three rules hold. Empty cells are ignored, and it does not matter whether the board can still be completed.

**Example 1:**

> **Input:** `board = [["5","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]`  
> **Output:** `true`  

**Example 2:**

> **Input:** `board = [["8","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]`  
> **Output:** `false`  
> **Explanation:** This is the first board with its top left 5 changed to 8, which puts two 8s in the top left box.  

**Constraints:**

 - `board.length == 9`
 - `board[i].length == 9`
 - `board[i][j]` is a digit `1-9` or `'.'`.
