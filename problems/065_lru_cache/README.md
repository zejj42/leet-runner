# 146. LRU Cache

<span class="badge medium">Medium</span> <span class="where">linkedList · First 75 · VII · Rounding Out</span>

<https://leetcode.com/problems/lru-cache/>
Build an `LRUCache`: a cache with limited room that, when it overflows, throws out the key that has gone unused the longest.

 - `LRUCache(int capacity)` creates an empty cache that holds at most `capacity` keys. `capacity` is positive.
 - `int get(int key)` returns the value of `key`, or `-1` if the cache does not hold it.
 - `void put(int key, int value)` sets the value of `key`, adding the key if it is new. If that leaves more than `capacity` keys, the least recently used one is removed.

Both a `get` that finds its key and any `put` count as using that key. `get` and `put` must each take constant time on average.

**Example 1:**

> **Calls:** `["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]`  
> **Arguments:** `[[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]`  
> **Output:** `[null, null, null, 1, null, -1, null, -1, 3, 4]`  
> **Explanation:** Adding key 3 removes key 2, and adding key 4 then removes key 1.  

**Constraints:**

 - `1 <= capacity <= 3000`
 - `0 <= key <= 10^4`
 - `0 <= value <= 10^5`
 - At most `2 * 10^5` calls will be made to `get` and `put`.
