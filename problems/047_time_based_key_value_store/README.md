# 981. Time Based Key-Value Store

<span class="badge medium">Medium</span> <span class="where">binarySearch · First 75 · V · Finding Rhythm</span>

<https://leetcode.com/problems/time-based-key-value-store/>
Build a `TimeMap`: a key-value store that remembers what each key held at different moments.

 - `TimeMap()` creates an empty store.
 - `void set(String key, String value, int timestamp)` records that `key` got `value` at time `timestamp`.
 - `String get(String key, int timestamp)` returns the value of `key` recorded at the latest time that is not after `timestamp`. If there is none, it returns `""`.

**Example 1:**

> **Calls:** `["TimeMap", "set", "get", "get", "set", "get", "get"]`  
> **Arguments:** `[[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]]`  
> **Output:** `[null, null, "bar", "bar", null, "bar2", "bar2"]`  
> **Explanation:** At time 3 the latest record is the one from time 1; from time 4 on it is `"bar2"`.  

**Constraints:**

 - `1 <= key.length, value.length <= 100`
 - `key` and `value` consist of lowercase English letters and digits.
 - `1 <= timestamp <= 10^7`
 - All the timestamps `timestamp` of `set` are strictly increasing.
 - At most `2 * 10^5` calls will be made to `set` and `get`.
