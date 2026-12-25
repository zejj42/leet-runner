# 41. First Missing Positive

<span class="badge hard">Hard</span> <span class="where">hash · Beyond 75 · XIX · Summit</span>

<https://leetcode.com/problems/first-missing-positive/>

The list `nums` holds integers in no particular order.

Return the smallest integer above zero that does not appear in it.

Your solution must take time that grows linearly with the length of the list and use only a constant amount of extra memory.

**Example 1:**

> **Input:** `nums = [1,2,0]`  
> **Output:** `3`  
> **Explanation:** Both `1` and `2` are there.  

**Example 2:**

> **Input:** `nums = [3,4,-1,1]`  
> **Output:** `2`  

**Example 3:**

> **Input:** `nums = [7,8,9,11,12]`  
> **Output:** `1`  
> **Explanation:** `1` is not there.  

**Constraints:**

 - `1 <= nums.length <= 10^5`
 - `-2^31 <= nums[i] <= 2^31 - 1`
