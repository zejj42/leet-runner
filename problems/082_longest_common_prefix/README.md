# 14. Longest Common Prefix

<span class="badge easy">Easy</span> <span class="where">string · Beyond 75 · IX · Second Wind</span>

<https://leetcode.com/problems/longest-common-prefix/>

You get a list of words, `strs`. Return the longest piece of text that every one of them starts with.

If they share no beginning at all, return the empty string `""`.

**Example 1:**

> **Input:** `strs = ["flower","flow","flight"]`  
> **Output:** `"fl"`  

**Example 2:**

> **Input:** `strs = ["dog","racecar","car"]`  
> **Output:** `""`  
> **Explanation:** The words do not even agree on the first letter.  

**Constraints:**

 - `1 <= strs.length <= 200`
 - `0 <= strs[i].length <= 200`
 - `strs[i]` holds only lowercase English letters, if it is not empty.
