# 17. Letter Combinations of a Phone Number

<span class="badge medium">Medium</span> <span class="where">recursion · First 75 · VII · Rounding Out</span>

<https://leetcode.com/problems/letter-combinations-of-a-phone-number/>

On a phone keypad each digit from `2` to `9` carries some letters:

 - `2` is `abc`, `3` is `def`, `4` is `ghi`, `5` is `jkl`
 - `6` is `mno`, `7` is `pqrs`, `8` is `tuv`, `9` is `wxyz`

You get a string of such digits, `digits`. Return every string you can spell by taking one letter for each digit, keeping the order of the digits.

The strings may be returned in any order.

**Example 1:**

> **Input:** `digits = "23"`  
> **Output:** `["ad","ae","af","bd","be","bf","cd","ce","cf"]`  

**Example 2:**

> **Input:** `digits = "2"`  
> **Output:** `["a","b","c"]`  

**Constraints:**

 - `1 <= digits.length <= 4`
 - Each character of `digits` is between `'2'` and `'9'`.
