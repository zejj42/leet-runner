# 50. Pow(x, n)

<span class="badge medium">Medium</span> <span class="where">math · Beyond 75 · XV · Filling In</span>

<https://leetcode.com/problems/powx-n/>

Given a number `x` and an integer `n`, return `x` raised to the power `n`.

An answer within `10^-5` of the true value is accepted.

**Example 1:**

> **Input:** `x = 2.00000, n = 10`  
> **Output:** `1024.00000`  

**Example 2:**

> **Input:** `x = 2.10000, n = 3`  
> **Output:** `9.26100`  

**Example 3:**

> **Input:** `x = 2.00000, n = -2`  
> **Output:** `0.25000`  
> **Explanation:** A negative power is one divided by the positive power: 1 / 4.  

**Constraints:**

 - `-100.0 < x < 100.0`
 - `-2^31 <= n <= 2^31-1`
 - `n` is an integer.
 - Either `x` is not zero or `n > 0`.
 - `-10^4 <= x^n <= 10^4`
