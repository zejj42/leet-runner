# 212. Word Search II

<span class="badge hard">Hard</span> <span class="where">graph · Beyond 75 · XVIII · Heavy Lifting</span>

<https://leetcode.com/problems/word-search-ii/>

You get an `m x n` grid of letters, `board`, and a list of words. Return the words that can be traced on the grid.

A word is traced letter by letter, each step moving one cell up, down, left or right. One word may not visit a cell twice.

Return each found word once, in any order.

**Example 1:**

> **Input:** `board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]], words = ["oath","pea","eat","rain"]`  
> **Output:** `["eat","oath"]`  

**Example 2:**

> **Input:** `board = [["a","b"],["c","d"]], words = ["abcb"]`  
> **Output:** `[]`  

**Constraints:**

 - `m == board.length`
 - `n == board[i].length`
 - `1 <= m, n <= 12`
 - `board[i][j]` is a lowercase English letter.
 - `1 <= words.length <= 3 * 10^4`
 - `1 <= words[i].length <= 10`
 - `words[i]` consists of lowercase English letters.
 - All the strings of `words` are unique.
