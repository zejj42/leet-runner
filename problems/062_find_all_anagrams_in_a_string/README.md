# 438. Find All Anagrams in a String

<span class="badge medium">Medium</span> <span class="where">string · First 75 · VII · Rounding Out</span>

<https://leetcode.com/problems/find-all-anagrams-in-a-string/>
You get two strings, `s` and `p`. An anagram of `p` is any rearrangement of all its letters.

Return every index of `s` at which a substring that is an anagram of `p` begins. The indices may be in **any order**.

**Example 1:**

> **Input:** `s = "cbaebabacd", p = "abc"`  
> **Output:** `[0,6]`  
> **Explanation:** `"cba"` starts at index 0 and `"bac"` at index 6.  

**Example 2:**

> **Input:** `s = "abab", p = "ab"`  
> **Output:** `[0,1,2]`  
> **Explanation:** `"ab"`, `"ba"` and `"ab"` start at indices 0, 1 and 2.  

**Constraints:**

 - `1 <= s.length, p.length <= 3 * 10^4`
 - `s` and `p` consist of lowercase English letters.
