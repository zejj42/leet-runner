# 416. Partition Equal Subset Sum

<span class="badge medium">Medium</span> <span class="where">dp · First 75 · VI · Going Deeper</span>

<https://leetcode.com/problems/partition-equal-subset-sum/>

You get a list of positive integers, `nums`.

Return `true` if every element can be put into one of two groups so that both groups have the same total, and `false` otherwise.

**Example 1:**

> **Input:** `nums = [1,5,11,5]`  
> **Output:** `true`  
> **Explanation:** The groups `[1,5,5]` and `[11]` both total `11`.  

**Example 2:**

> **Input:** `nums = [1,2,3,5]`  
> **Output:** `false`  

**Constraints:**

 - `1 <= nums.length <= 200`
 - `1 <= nums[i] <= 100`
