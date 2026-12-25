# 8. String to Integer (atoi)

<span class="badge medium">Medium</span> <span class="where">string · First 75 · VI · Going Deeper</span>

<https://leetcode.com/problems/string-to-integer-atoi/>

Write `myAtoi(s)`, which reads a whole number from the start of the string `s` and returns it as a signed 32-bit integer. The reading goes like this:

 1. Skip any spaces (`" "`) at the front.
 2. A `'-'` or `'+'` found right there sets the sign. With neither, the number is positive.
 3. Take the digits that follow, up to the first character that is not a digit or up to the end. Leading zeros do not count. With no digits at all, the number is 0.
 4. A number below `-2^31` becomes `-2^31`, and one above `2^31 - 1` becomes `2^31 - 1`.

Do the conversion yourself: built-in functions that turn a string into a number, such as `int()`, are not allowed.

**Example 1:**

> **Input:** `s = "42"`  
> **Output:** `42`  

**Example 2:**

> **Input:** `s = "   -042"`  
> **Output:** `-42`  

**Example 3:**

> **Input:** `s = "1337c0d3"`  
> **Output:** `1337`  
> **Explanation:** Reading stops at the letter.  

**Example 4:**

> **Input:** `s = "0-1"`  
> **Output:** `0`  
> **Explanation:** Reading stops at the minus sign.  

**Example 5:**

> **Input:** `s = "words and 987"`  
> **Output:** `0`  
> **Explanation:** The first character is not a digit, so nothing is read.  

**Constraints:**

 - `0 <= s.length <= 200`
 - `s` contains only English letters (both cases), digits, `' '`, `'+'`, `'-'` and `'.'`.
