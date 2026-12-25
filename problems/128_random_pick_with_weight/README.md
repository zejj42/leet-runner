# 528. Random Pick with Weight

<span class="badge medium">Medium</span> <span class="where">math · Beyond 75 · XIV · Deeper Still</span>

<https://leetcode.com/problems/random-pick-with-weight/>

You get a list `w` of positive integers, where `w[i]` is the weight of index `i`. Build a `Solution` that picks indices at random, the heavier ones more often.

 - `Solution(int[] w)` receives the weights.
 - `int pickIndex()` returns a random index of `w`. The chance of index `i` is its share of the total weight: `w[i] / sum(w)`.

With `w = [1, 3]`, index `0` should come up a quarter of the time and index `1` three quarters.

Being random, the picks are not compared with fixed answers. Over thousands of them, each index has to come up about as often as its weight says.

**Example 1:**

> **Calls:** `["Solution", "pickIndex"]`  
> **Arguments:** `[[[1]], []]`  
> **Output:** `[null, 0]`  
> **Explanation:** There is only one index to pick.  

**Example 2:**

> **Calls:** `["Solution", "pickIndex", "pickIndex", "pickIndex", "pickIndex", "pickIndex"]`  
> **Arguments:** `[[[1, 3]], [], [], [], [], []]`  
> **Output:** `[null, 1, 1, 1, 1, 0]`  
> **Explanation:** This is one of many right outputs. Index 1 is simply more likely.  

**Constraints:**

 - `1 <= w.length <= 10^4`
 - `1 <= w[i] <= 10^5`
 - `pickIndex` is called at most `10^4` times.
