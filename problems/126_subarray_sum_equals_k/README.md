# 560. Subarray Sum Equals K

<span class="badge medium">Medium</span> <span class="where">array · Beyond 75 · XIV · Deeper Still</span>

<https://leetcode.com/problems/subarray-sum-equals-k/>

You get a list of integers, `nums`, and an integer `k`.

Count the subarrays whose values add up to `k`. A subarray is a **non-empty** stretch of neighbouring elements. Stretches at different positions are counted separately, even if they hold the same values.

**Example 1:**

> **Input:** `nums = [1,1,1], k = 2`  
> **Output:** `2`  

**Example 2:**

> **Input:** `nums = [1,2,3], k = 3`  
> **Output:** `2`  

**Constraints:**

 - `1 <= nums.length <= 2 * 10^4`
 - `-1000 <= nums[i] <= 1000`
 - `-10^7 <= k <= 10^7`
