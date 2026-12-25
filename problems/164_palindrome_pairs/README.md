# 336. Palindrome Pairs

<span class="badge hard">Hard</span> <span class="where">string · Beyond 75 · XIX · Summit</span>

<https://leetcode.com/problems/palindrome-pairs/>

You get a list of distinct strings, `words`, numbered from `0`. Find every ordered pair of two different positions `(i, j)` for which `words[i]` followed by `words[j]` reads the same forwards and backwards.

Return all such pairs as `[i, j]`, in any order.

The total running time must grow in proportion to the combined length of all the words.

**Example 1:**

> **Input:** `words = ["abcd","dcba","lls","s","sssll"]`  
> **Output:** `[[0,1],[1,0],[3,2],[2,4]]`  

**Example 2:**

> **Input:** `words = ["bat","tab","cat"]`  
> **Output:** `[[0,1],[1,0]]`  

**Example 3:**

> **Input:** `words = ["a",""]`  
> **Output:** `[[0,1],[1,0]]`  

**Constraints:**

 - `1 <= words.length <= 5000`
 - `0 <= words[i].length <= 300`
 - `words[i]` consists of lowercase English letters.
 - All the strings of `words` are distinct.
