# 383. Ransom Note

<span class="badge easy">Easy</span> <span class="where">hash · First 75 · II · Groundwork</span>

<https://leetcode.com/problems/ransom-note/>

You get two strings, `ransomNote` and `magazine`. You want to spell `ransomNote` with letters taken from `magazine`, where every letter of `magazine` may be taken at most once.

Return `true` if this can be done, and `false` if it cannot.

**Example 1:**

> **Input:** `ransomNote = "a", magazine = "b"`  
> **Output:** `false`  

**Example 2:**

> **Input:** `ransomNote = "aa", magazine = "ab"`  
> **Output:** `false`  

**Example 3:**

> **Input:** `ransomNote = "aa", magazine = "aab"`  
> **Output:** `true`  

**Constraints:**

 - `1 <= ransomNote.length, magazine.length <= 10^5`
 - `ransomNote` and `magazine` contain only lowercase English letters.
