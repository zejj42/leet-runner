# 211. Design Add and Search Words Data Structure

<span class="badge medium">Medium</span> <span class="where">trie · Beyond 75 · XI · Stepping Up Again</span>

<https://leetcode.com/problems/design-add-and-search-words-data-structure/>

Build a class that stores words and answers whether a pattern matches any of them.

 - `WordDictionary()` starts with no words.
 - `addWord(word)` stores `word`.
 - `search(word)` returns `true` if some stored word has the same length as `word` and agrees with it at every position, where a `'.'` in `word` agrees with any letter. Otherwise it returns `false`.

**Example 1:**

> **Calls:** `["WordDictionary","addWord","addWord","addWord","search","search","search","search"]`  
> **Arguments:** `[[],["bad"],["dad"],["mad"],["pad"],["bad"],[".ad"],["b.."]]`  
> **Output:** `[null,null,null,null,false,true,true,true]`  

**Constraints:**

 - `1 <= word.length <= 25`
 - `addWord` gets lowercase English letters only.
 - `search` gets lowercase English letters and `'.'`, with at most `2` dots.
 - At most `10^4` calls in total to `addWord` and `search`.
