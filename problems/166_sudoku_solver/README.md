# 37. Sudoku Solver

<span class="badge hard">Hard</span> <span class="where">matrix · Beyond 75 · XIX · Summit</span>

<https://leetcode.com/problems/sudoku-solver/>

`board` is a partly filled Sudoku grid with `9` rows and `9` columns, where `'.'` marks an empty cell. Fill every empty cell so that each row, each column and each of the nine `3x3` blocks holds every digit from `1` to `9` once.

Change `board` itself and return nothing.

**Example 1:**

> **Input:** `board = [["5","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]`  
> **Output:** `[["5","3","4","6","7","8","9","1","2"],["6","7","2","1","9","5","3","4","8"],["1","9","8","3","4","2","5","6","7"],["8","5","9","7","6","1","4","2","3"],["4","2","6","8","5","3","7","9","1"],["7","1","3","9","2","4","8","5","6"],["9","6","1","5","3","7","2","8","4"],["2","8","7","4","1","9","6","3","5"],["3","4","5","2","8","6","1","7","9"]]`  

**Constraints:**

 - `board.length == 9`
 - `board[i].length == 9`
 - `board[i][j]` is a digit from `1` to `9` or `'.'`.
 - The given puzzle has exactly one solution.
