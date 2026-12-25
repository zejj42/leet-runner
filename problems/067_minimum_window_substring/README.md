# 76. Minimum Window Substring

<span class="badge hard">Hard</span> <span class="where">string · First 75 · VIII · Heavy Lifting</span>

<https://leetcode.com/problems/minimum-window-substring/>
You get two strings, `s` and `t`. Find the shortest substring of `s` that holds every character of `t`, as many times as `t` has it. Upper and lower case are different characters.

Return that substring, or the empty string `""` if `s` has none. The inputs are chosen so that there is only one shortest answer.

**Example 1:**

> **Input:** `s = "ADOBECODEBANC", t = "ABC"`  
> **Output:** `"BANC"`  
> **Explanation:** No shorter stretch of `s` has an A, a B and a C.  

**Example 2:**

> **Input:** `s = "a", t = "a"`  
> **Output:** `"a"`  

**Example 3:**

> **Input:** `s = "a", t = "aa"`  
> **Output:** `""`  
> **Explanation:** `t` needs two of `a`, and `s` has one.  

**Constraints:**

 - `m == s.length`
 - `n == t.length`
 - `1 <= m, n <= 10^5`
 - `s` and `t` consist of uppercase and lowercase English letters.
