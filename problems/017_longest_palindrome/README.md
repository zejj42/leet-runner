# 409. Longest Palindrome

<span class="badge easy">Easy</span> <span class="where">string · First 75 · II · Groundwork</span>

<https://leetcode.com/problems/longest-palindrome/>

You get a string `s` of letters. You may pick any of them and put them in any order, using each at most once.

Return the length of the **longest palindrome** you can make this way. A capital letter and its small form count as different letters, so `"Aa"` is not a palindrome.

**Example 1:**

> **Input:** `s = "abccccdd"`  
> **Output:** `7`  
> **Explanation:** For instance "dccaccd".  

**Example 2:**

> **Input:** `s = "a"`  
> **Output:** `1`  
> **Explanation:** The one letter is a palindrome by itself.  

**Constraints:**

 - `1 <= s.length <= 2000`
 - `s` contains only English letters, lowercase, uppercase or both.
