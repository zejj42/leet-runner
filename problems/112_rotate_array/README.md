# 189. Rotate Array

<span class="badge medium">Medium</span> <span class="where">array · Beyond 75 · XII · Building Higher</span>

<https://leetcode.com/problems/rotate-array/>

Shift every value of the list `nums` to the right by `k` places, where `k` is zero or more. A value pushed past the end comes back in at the front.

Change the list itself. Nothing is returned.

**Example 1:**

> **Input:** `nums = [1,2,3,4,5,6,7], k = 3`  
> **Output:** `[5,6,7,1,2,3,4]`  
> **Explanation:** The last three values move to the front.  

**Example 2:**

> **Input:** `nums = [-1,-100,3,99], k = 2`  
> **Output:** `[3,99,-1,-100]`  

**Constraints:**

 - `1 <= nums.length <= 10^5`
 - `-2^31 <= nums[i] <= 2^31 - 1`
 - `0 <= k <= 10^5`
