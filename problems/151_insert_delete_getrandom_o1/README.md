# 380. Insert Delete GetRandom O(1)

<span class="badge medium">Medium</span> <span class="where">hash · Beyond 75 · XVII · Loose Ends</span>

<https://leetcode.com/problems/insert-delete-getrandom-o1/>

Build a `RandomizedSet`: a set of integers that can also hand out a random one of its values.

 - `RandomizedSet()` creates an empty set.
 - `bool insert(int val)` adds `val`. It returns `true` if `val` was not in the set yet, and `false` if it was.
 - `bool remove(int val)` takes `val` out. It returns `true` if `val` was in the set, and `false` if it was not.
 - `int getRandom()` returns a random value from the set, each with the **same chance**. The set is never empty at that time.

Each of the three must take constant time on average.

Any value in the set is accepted from a single `getRandom`. Over thousands of calls, all values have to come up about equally often.

**Example 1:**

> **Calls:** `["RandomizedSet", "insert", "remove", "insert", "getRandom", "remove", "insert", "getRandom"]`  
> **Arguments:** `[[], [1], [2], [2], [], [1], [2], []]`  
> **Output:** `[null, true, false, true, 2, true, false, 2]`  
> **Explanation:** The first `getRandom` may also return 1. The last one can only return 2.  

**Constraints:**

 - `-2^31 <= val <= 2^31 - 1`
 - At most `2 * 10^5` calls are made to `insert`, `remove` and `getRandom`.
 - The set holds at least one value whenever `getRandom` is called.
