# 338. Counting Bits

<span class="badge easy">Easy</span> <span class="where">binary · Beyond 75 · IX · Second Wind</span>

<https://leetcode.com/problems/counting-bits/>

You get a whole number `n`. Return a list of length `n + 1` whose entry at position `i` is how many `1` digits `i` has when written in binary, for every `i` from `0` to `n`.

Do not use a built-in function that counts bits.

**Example 1:**

> **Input:** `n = 2`  
> **Output:** `[0,1,1]`  
> **Explanation:** In binary the numbers are 0, 1 and 10.  

**Example 2:**

> **Input:** `n = 5`  
> **Output:** `[0,1,1,2,1,2]`  
> **Explanation:** In binary the numbers are 0, 1, 10, 11, 100 and 101.  

**Constraints:**

 - `0 <= n <= 10^5`
