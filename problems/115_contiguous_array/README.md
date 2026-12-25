# 525. Contiguous Array

<span class="badge medium">Medium</span> <span class="where">array · Beyond 75 · XIII · Keeping Rhythm</span>

<https://leetcode.com/problems/contiguous-array/>

The list `nums` holds only zeros and ones.

Return the length of the longest unbroken stretch of it that has as many `0` values as `1` values. If there is no such stretch, the answer is `0`.

**Example 1:**

> **Input:** `nums = [0,1]`  
> **Output:** `2`  

**Example 2:**

> **Input:** `nums = [0,1,0]`  
> **Output:** `2`  
> **Explanation:** Either the first two values or the last two.  

**Example 3:**

> **Input:** `nums = [0,1,1,1,1,1,0,0,0]`  
> **Output:** `6`  
> **Explanation:** The last six values are three ones and three zeros.  

**Constraints:**

 - `1 <= nums.length <= 10^5`
 - `nums[i]` is either `0` or `1`.
