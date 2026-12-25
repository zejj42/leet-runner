# 91. Decode Ways

<span class="badge medium">Medium</span> <span class="where">dp · Beyond 75 · XV · Filling In</span>

<https://leetcode.com/problems/decode-ways/>

Letters are written as numbers: `A` is `"1"`, `B` is `"2"`, and so on up to `Z`, which is `"26"`. A whole message is these numbers written one after another with nothing between them.

Given such a string of digits, `s`, return how many different letter messages it could stand for. The digits must be cut into pieces that are each one of `"1"` to `"26"`, so a piece may not start with `0`: `"06"` is not a way to write `F`. If no cut works, return `0`.

The count is small enough for a **32-bit** integer.

**Example 1:**

> **Input:** `s = "12"`  
> **Output:** `2`  
> **Explanation:** `"AB"` or `"L"`.  

**Example 2:**

> **Input:** `s = "226"`  
> **Output:** `3`  
> **Explanation:** `"BZ"`, `"VF"` or `"BBF"`.  

**Example 3:**

> **Input:** `s = "06"`  
> **Output:** `0`  
> **Explanation:** No piece may start with `0`.  

**Constraints:**

 - `1 <= s.length <= 100`
 - `s` contains only digits and may start with zeros.
