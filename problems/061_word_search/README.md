# 79. Word Search

<span class="badge medium">Medium</span> <span class="where">graph · First 75 · VII · Rounding Out</span>

<https://leetcode.com/problems/word-search/>

The grid `board` has `m` rows and `n` columns, with one letter in each cell. You also get a string called `word`.

Decide whether `word` can be spelled by a path through the grid: answer `true` or `false`. The path may start anywhere, each next letter is in a cell directly above, below, left or right of the previous one, and no cell is used twice. Upper and lower case letters are different letters.

**Example 1:**

> **Input:** `board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"`  
> **Output:** `true`  

**Example 2:**

> **Input:** `board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "SEE"`  
> **Output:** `true`  

**Example 3:**

> **Input:** `board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCB"`  
> **Output:** `false`  
> **Explanation:** The only `B` next to the `C` is the one already used.  

**Constraints:**

 - `m == board.length`
 - `n == board[i].length`
 - `1 <= m, n <= 6`
 - `1 <= word.length <= 15`
 - `board` and `word` consist of lowercase and uppercase English letters only.
