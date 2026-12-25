# 190. Reverse Bits

<span class="badge easy">Easy</span> <span class="where">binary · Beyond 75 · X · Firmer Ground</span>

<https://leetcode.com/problems/reverse-bits/>

You get an integer `n`. Write it as exactly 32 binary digits, with zeros in front if needed, put those digits in the opposite order, and return the number they now make.

**Example 1:**

> **Input:** `n = 43261596`  
> **Output:** `964176192`  
> **Explanation:** 00000010100101000001111010011100 turns into 00111001011110000010100101000000.  

**Example 2:**

> **Input:** `n = 2147483644`  
> **Output:** `1073741822`  
> **Explanation:** 01111111111111111111111111111100 turns into 00111111111111111111111111111110.  

**Constraints:**

 - `0 <= n <= 2^31 - 2`
 - `n` is even.
