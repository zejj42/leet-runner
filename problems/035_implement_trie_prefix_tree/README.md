# 208. Implement Trie (Prefix Tree)

<span class="badge medium">Medium</span> <span class="where">trie · First 75 · IV · Building Blocks</span>

<https://leetcode.com/problems/implement-trie-prefix-tree/>
Build a `Trie`: a store of words that can be asked about whole words and about their beginnings.

 - `Trie()` creates an empty store.
 - `void insert(String word)` adds `word`.
 - `boolean search(String word)` returns `true` only if exactly `word` was added earlier.
 - `boolean startsWith(String prefix)` returns `true` if at least one added word begins with `prefix`. A word counts as a beginning of itself.

**Example 1:**

> **Calls:** `["Trie", "insert", "search", "search", "startsWith", "insert", "search"]`  
> **Arguments:** `[[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]`  
> **Output:** `[null, null, true, false, true, null, true]`  
> **Explanation:** At first `"app"` is only the start of `"apple"`; after it is added it is a word too.  

**Constraints:**

 - `1 <= word.length, prefix.length <= 2000`
 - `word` and `prefix` consist only of lowercase English letters.
 - At most `3 * 10^4` calls **in total** will be made to `insert`, `search`, and `startsWith`.
