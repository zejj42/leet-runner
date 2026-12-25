# 238. Product of Array Except Self

<span class="badge medium">Medium</span> <span class="where">array · First 75 · IV · Building Blocks</span>

<https://leetcode.com/problems/product-of-array-except-self/>

Given a list of integers `nums`, return a list `answer` of the same length, where `answer[i]` is every element of `nums` multiplied together, leaving out `nums[i]`.

Products of the elements at the start of the list, or at its end, always fit in a **32-bit** integer.

Division is not allowed, and the running time must grow linearly with the length of the list.

**Example 1:**

> **Input:** `nums = [1,2,3,4]`  
> **Output:** `[24,12,8,6]`  

**Example 2:**

> **Input:** `nums = [-1,1,0,-3,3]`  
> **Output:** `[0,0,9,0,0]`  

**Constraints:**

 - `2 <= nums.length <= 10^5`
 - `-30 <= nums[i] <= 30`
 - Every `answer[i]` fits in a **32-bit** integer.
