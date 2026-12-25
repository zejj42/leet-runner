# 152. Maximum Product Subarray

<span class="badge medium">Medium</span> <span class="where">dp · Beyond 75 · XI · Stepping Up Again</span>

<https://leetcode.com/problems/maximum-product-subarray/>

You get an integer array `nums`. Among all its subarrays (non-empty runs of neighbouring elements), find the largest value you can get by multiplying the elements of one together, and return that *product*.

A run of one element has that element as its product. The answer fits in a **32-bit** integer.

**Example 1:**

> **Input:** `nums = [2,3,-2,4]`  
> **Output:** `6`  
> **Explanation:** The run `[2,3]` gives `6`.  

**Example 2:**

> **Input:** `nums = [-2,0,-1]`  
> **Output:** `0`  
> **Explanation:** `-2` and `-1` are not neighbours, so they cannot be multiplied together.  

**Constraints:**

 - `1 <= nums.length <= 2 * 10^4`
 - `-10 <= nums[i] <= 10`
 - The product of every subarray of `nums` fits in a **32-bit** integer.
