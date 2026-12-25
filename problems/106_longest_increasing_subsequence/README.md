# 300. Longest Increasing Subsequence

<span class="badge medium">Medium</span> <span class="where">dp · Beyond 75 · XII · Building Higher</span>

<https://leetcode.com/problems/longest-increasing-subsequence/>

You get an integer array `nums`. A subsequence is what is left after deleting any number of elements, keeping the others in their order.

Return the length of the longest subsequence in which every element is **strictly larger** than the one before it.

**Example 1:**

> **Input:** `nums = [10,9,2,5,3,7,101,18]`  
> **Output:** `4`  
> **Explanation:** One such choice is `[2,3,7,101]`.  

**Example 2:**

> **Input:** `nums = [0,1,0,3,2,3]`  
> **Output:** `4`  

**Example 3:**

> **Input:** `nums = [7,7,7,7,7,7,7]`  
> **Output:** `1`  

**Constraints:**

 - `1 <= nums.length <= 2500`
 - `-10^4 <= nums[i] <= 10^4`
