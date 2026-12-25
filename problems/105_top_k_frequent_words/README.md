# 692. Top K Frequent Words

<span class="badge medium">Medium</span> <span class="where">heap · Beyond 75 · XI · Stepping Up Again</span>

<https://leetcode.com/problems/top-k-frequent-words/>

From the list `words`, return the `k` distinct words that occur most often.

The word with the higher count comes first. Words with equal counts are ordered alphabetically, and that order also decides which of them make it into the answer.

**Example 1:**

> **Input:** `words = ["i","love","leetcode","i","love","coding"], k = 2`  
> **Output:** `["i","love"]`  

**Example 2:**

> **Input:** `words = ["the","day","is","sunny","the","the","the","sunny","is","is"], k = 4`  
> **Output:** `["the","is","sunny","day"]`  

**Constraints:**

 - `1 <= words.length <= 500`
 - `1 <= words[i].length <= 10`
 - `words[i]` consists of lowercase English letters.
 - `k` is between `1` and the number of distinct words.
