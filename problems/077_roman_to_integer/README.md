# 13. Roman to Integer

<span class="badge easy">Easy</span> <span class="where">math · Beyond 75 · IX · Second Wind</span>

<https://leetcode.com/problems/roman-to-integer/>

You get a Roman numeral, `s`. Return the number it stands for.

The seven letters and their values are:

 - `I` = 1, `V` = 5
 - `X` = 10, `L` = 50
 - `C` = 100, `D` = 500
 - `M` = 1000

Usually the letters go from the biggest value to the smallest, and you add them up. In six cases a smaller letter stands in front of a bigger one, and then it is taken away from it:

 - `I` before `V` or `X` gives 4 or 9.
 - `X` before `L` or `C` gives 40 or 90.
 - `C` before `D` or `M` gives 400 or 900.

**Example 1:**

> **Input:** `s = "III"`  
> **Output:** `3`  
> **Explanation:** Three ones.  

**Example 2:**

> **Input:** `s = "LVIII"`  
> **Output:** `58`  
> **Explanation:** 50 + 5 + 3.  

**Example 3:**

> **Input:** `s = "MCMXCIV"`  
> **Output:** `1994`  
> **Explanation:** 1000 + 900 + 90 + 4.  

**Constraints:**

 - `1 <= s.length <= 15`
 - Every character of `s` is one of `I`, `V`, `X`, `L`, `C`, `D`, `M`.
 - `s` is a correct Roman numeral for a number from `1` to `3999`.
