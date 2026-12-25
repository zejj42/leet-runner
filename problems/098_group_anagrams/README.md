# 49. Group Anagrams

<span class="badge medium">Medium</span> <span class="where">string · Beyond 75 · XI · Stepping Up Again</span>

<https://leetcode.com/problems/group-anagrams/>

Two strings are anagrams when one can be turned into the other by rearranging its letters, using each letter exactly as many times as it occurs.

Split the strings of `strs` into groups so that two strings share a group exactly when they are anagrams. A string that appears several times is listed that many times. The groups, and the strings inside a group, may be in any order.

**Example 1:**

> **Input:** `strs = ["eat","tea","tan","ate","nat","bat"]`  
> **Output:** `[["bat"],["nat","tan"],["ate","eat","tea"]]`  

**Example 2:**

> **Input:** `strs = [""]`  
> **Output:** `[[""]]`  

**Example 3:**

> **Input:** `strs = ["a"]`  
> **Output:** `[["a"]]`  

**Constraints:**

 - `1 <= strs.length <= 10^4`
 - `0 <= strs[i].length <= 100`
 - `strs[i]` consists of lowercase English letters.
