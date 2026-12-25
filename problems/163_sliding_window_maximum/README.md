# 239. Sliding Window Maximum

<span class="badge hard">Hard</span> <span class="where">array · Beyond 75 · XIX · Summit</span>

<https://leetcode.com/problems/sliding-window-maximum/>

A window covers `k` neighbouring values of the list `nums`. It starts at the left end and shifts one place to the right at a time until it reaches the right end.

Return a list with the largest value inside the window at each of its positions, from left to right.

**Example 1:**

> **Input:** `nums = [1,3,-1,-3,5,3,6,7], k = 3`  
> **Output:** `[3,3,5,5,6,7]`  
> **Explanation:** The first window is `[1,3,-1]` and the last is `[3,6,7]`.  

**Example 2:**

> **Input:** `nums = [1], k = 1`  
> **Output:** `[1]`  

**Constraints:**

 - `1 <= nums.length <= 10^5`
 - `-10^4 <= nums[i] <= 10^4`
 - `1 <= k <= nums.length`
