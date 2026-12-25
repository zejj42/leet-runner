# 269. Alien Dictionary

<span class="badge hard">Hard</span> <span class="where">graph · Beyond 75 · XVIII · Heavy Lifting</span>

<https://leetcode.com/problems/alien-dictionary/>

A foreign language uses our lowercase letters, but its alphabet has them in another order, which you do not know. `words` is a list of words said to be sorted alphabetically by the rules of that language.

Work out the order. Return a string with each letter that occurs in `words` exactly once, arranged so that the list is sorted correctly. If several arrangements fit, **any of them** is accepted. If none does, return `""`.

Sorting works as in our dictionaries: the first place where two words differ decides, and a word comes before any longer word that begins with it.

**Example 1:**

> **Input:** `words = ["wrt","wrf","er","ett","rftt"]`  
> **Output:** `"wertf"`  

**Example 2:**

> **Input:** `words = ["z","x"]`  
> **Output:** `"zx"`  

**Example 3:**

> **Input:** `words = ["z","x","z"]`  
> **Output:** `""`  
> **Explanation:** `z` would have to come both before and after `x`.  

**Constraints:**

 - `1 <= words.length <= 100`
 - `1 <= words[i].length <= 100`
 - `words[i]` consists of lowercase English letters only.
