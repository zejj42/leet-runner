# 128. Longest Consecutive Sequence

<span class="badge medium">Medium</span> <span class="where">array · Beyond 75 · XII · Building Higher</span>

<https://leetcode.com/problems/longest-consecutive-sequence/>

You get a list of integers, `nums`, in no particular order.

Find the longest run of whole numbers that follow each other, like `7, 8, 9`, with every one of them present somewhere in the list. Return how many numbers that run has. Their positions in the list do not matter, and a repeated value counts once.

Your solution must take time that grows linearly with the length of the list.

**Example 1:**

> **Input:** `nums = [100,4,200,1,3,2]`  
> **Output:** `4`  
> **Explanation:** The run is `1, 2, 3, 4`.  

**Example 2:**

> **Input:** `nums = [0,3,7,2,5,8,4,6,0,1]`  
> **Output:** `9`  

**Example 3:**

> **Input:** `nums = [1,0,1,2]`  
> **Output:** `3`  

**Constraints:**

 - `0 <= nums.length <= 10^5`
 - `-10^9 <= nums[i] <= 10^9`
