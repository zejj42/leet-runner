# 16. 3Sum Closest

<span class="badge medium">Medium</span> <span class="where">array · Beyond 75 · XVI · Closing the Mediums</span>

<https://leetcode.com/problems/3sum-closest/>

You get a list of integers, `nums`, and an integer `target`.

Pick three elements at **different positions** so that their total is as near to `target` as possible, and return that total. The inputs are such that only one total is the nearest.

**Example 1:**

> **Input:** `nums = [-1,2,1,-4], target = 1`  
> **Output:** `2`  
> **Explanation:** The total `-1 + 2 + 1` is one away from the target.  

**Example 2:**

> **Input:** `nums = [0,0,0], target = 1`  
> **Output:** `0`  
> **Explanation:** There is only one way to pick.  

**Constraints:**

 - `3 <= nums.length <= 500`
 - `-1000 <= nums[i] <= 1000`
 - `-10^4 <= target <= 10^4`
