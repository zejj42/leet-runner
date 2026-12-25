# 632. Smallest Range Covering Elements from K Lists

<span class="badge hard">Hard</span> <span class="where">heap · Beyond 75 · XIX · Summit</span>

<https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/>

There are `k` lists of integers, and each one never decreases from left to right. Pick a range `[a, b]`, ends included, so that every list has at least one of its numbers inside it, and return the smallest such range.

Of two ranges, the one with the smaller width `b - a` is the smaller. With equal widths, the one that starts lower is the smaller.

**Example 1:**

> **Input:** `nums = [[4,10,15,24,26],[0,9,12,20],[5,18,22,30]]`  
> **Output:** `[20,24]`  
> **Explanation:** The range holds 24 from the first list, 20 from the second and 22 from the third.  

**Example 2:**

> **Input:** `nums = [[1,2,3],[1,2,3],[1,2,3]]`  
> **Output:** `[1,1]`  

**Constraints:**

 - `nums.length == k`
 - `1 <= k <= 3500`
 - `1 <= nums[i].length <= 50`
 - `-10^5 <= nums[i][j] <= 10^5`
 - `nums[i]` is sorted in **non-decreasing** order.
