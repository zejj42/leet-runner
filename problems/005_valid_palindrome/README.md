# 125. Valid Palindrome

<span class="badge easy">Easy</span> <span class="where">string · First 75 · I · Warm-Up</span>

<https://leetcode.com/problems/valid-palindrome/>

You get a string `s`. First turn every capital letter into its small form, then throw away every character that is not a letter or a digit.

Return `true` if what is left is a **palindrome**, meaning it reads the same from either end, and `false` if it is not.

**Example 1:**

> **Input:** `s = "A man, a plan, a canal: Panama"`  
> **Output:** `true`  
> **Explanation:** What remains is "amanaplanacanalpanama".  

**Example 2:**

> **Input:** `s = "race a car"`  
> **Output:** `false`  
> **Explanation:** What remains is "raceacar", which differs from its reverse.  

**Example 3:**

> **Input:** `s = " "`  
> **Output:** `true`  
> **Explanation:** Nothing remains, and an empty string counts as a palindrome.  

**Constraints:**

 - `1 <= s.length <= 2 * 10^5`
 - `s` is made of printable ASCII characters only.
