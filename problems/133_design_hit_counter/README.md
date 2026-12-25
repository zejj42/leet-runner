# 362. Design Hit Counter

<span class="badge medium">Medium</span> <span class="where">queue · Beyond 75 · XV · Filling In</span>

<https://leetcode.com/problems/design-hit-counter/>

Build a `HitCounter`, which tells how many hits there were in the last five minutes, that is `300` seconds.

 - `HitCounter()` creates a counter without hits.
 - `void hit(int timestamp)` records one hit at second `timestamp`. Several hits may fall in the same second.
 - `int getHits(int timestamp)` returns the number of hits in the `300` seconds that end with second `timestamp`, that one included.

The calls come in order of time: no `timestamp` is smaller than the one before it.

**Example 1:**

> **Calls:** `["HitCounter", "hit", "hit", "hit", "getHits", "hit", "getHits", "getHits"]`  
> **Arguments:** `[[], [1], [2], [3], [4], [300], [300], [301]]`  
> **Output:** `[null, null, null, null, 3, null, 4, 3]`  
> **Explanation:** At second 301, the hit of second 1 is no longer among the last 300 seconds.  

**Constraints:**

 - `1 <= timestamp <= 2 * 10^9`
 - No call has a smaller `timestamp` than the call before it.
 - At most `300` calls are made to `hit` and `getHits`.
