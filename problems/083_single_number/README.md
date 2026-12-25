# 136. Single Number

<span class="badge easy">Easy</span> <span class="where">binary · Beyond 75 · IX · Second Wind</span>

<https://leetcode.com/problems/single-number/>

You get a list of integers, `nums`, that is not empty. One value in it appears once and every other value appears exactly twice. Return the one that appears once.

Your solution must run in linear time and use only a constant amount of extra memory.

**Example 1:**

> **Input:** `nums = [2,2,1]`  
> **Output:** `1`  

**Example 2:**

> **Input:** `nums = [4,1,2,1,2]`  
> **Output:** `4`  

**Example 3:**

> **Input:** `nums = [1]`  
> **Output:** `1`  

**Constraints:**

 - `1 <= nums.length <= 3 * 10^4`
 - `-3 * 10^4 <= nums[i] <= 3 * 10^4`
 - Every value appears twice, apart from one that appears once.
