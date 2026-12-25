# 287. Find the Duplicate Number

<span class="badge medium">Medium</span> <span class="where">binary · Beyond 75 · XI · Stepping Up Again</span>

<https://leetcode.com/problems/find-the-duplicate-number/>

The list `nums` holds `n + 1` integers, each between `1` and `n`. Exactly one value appears more than once, possibly many times. Return that value.

Leave `nums` unchanged and use only a constant amount of extra memory.

**Example 1:**

> **Input:** `nums = [1,3,4,2,2]`  
> **Output:** `2`  

**Example 2:**

> **Input:** `nums = [3,1,3,4,2]`  
> **Output:** `3`  

**Example 3:**

> **Input:** `nums = [3,3,3,3,3]`  
> **Output:** `3`  

**Constraints:**

 - `1 <= n <= 10^5`
 - `nums.length == n + 1`
 - `1 <= nums[i] <= n`
 - Every integer in `nums` appears only once, except exactly one integer, which appears two or more times.
