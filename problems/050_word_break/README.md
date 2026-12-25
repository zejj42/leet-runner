# 139. Word Break

<span class="badge medium">Medium</span> <span class="where">trie · First 75 · VI · Going Deeper</span>

<https://leetcode.com/problems/word-break/>

You get a string `s` and a list of words, `wordDict`.

Return `true` if `s` can be cut into pieces so that every piece is a word of the list, and `false` otherwise. A word may serve for any number of pieces, and not every word has to appear.

**Example 1:**

> **Input:** `s = "leetcode", wordDict = ["leet","code"]`  
> **Output:** `true`  
> **Explanation:** The pieces are `"leet"` and `"code"`.  

**Example 2:**

> **Input:** `s = "applepenapple", wordDict = ["apple","pen"]`  
> **Output:** `true`  
> **Explanation:** `"apple"`, `"pen"`, then `"apple"` again.  

**Example 3:**

> **Input:** `s = "catsandog", wordDict = ["cats","dog","sand","and","cat"]`  
> **Output:** `false`  

**Constraints:**

 - `1 <= s.length <= 300`
 - `1 <= wordDict.length <= 1000`
 - `1 <= wordDict[i].length <= 20`
 - `s` and every `wordDict[i]` contain only lowercase English letters.
 - No word is listed twice in `wordDict`.
