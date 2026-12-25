# 268. Missing Number

<span class="badge easy">Easy</span> <span class="where">binary · Beyond 75 · IX · Second Wind</span>

<https://leetcode.com/problems/missing-number/>

You get a list `nums` of `n` different numbers, each between `0` and `n`. That range holds `n + 1` numbers, so exactly one of them is not in the list. Return it.

**Example 1:**

> **Input:** `nums = [3,0,1]`  
> **Output:** `2`  
> **Explanation:** There are 3 numbers, so the range is 0 to 3, and 2 is absent.  

**Example 2:**

> **Input:** `nums = [0,1]`  
> **Output:** `2`  
> **Explanation:** The range is 0 to 2.  

**Example 3:**

> **Input:** `nums = [9,6,4,2,3,5,7,0,1]`  
> **Output:** `8`  
> **Explanation:** The range is 0 to 9.  

**Constraints:**

 - `n == nums.length`
 - `1 <= n <= 10^4`
 - `0 <= nums[i] <= n`
 - No number appears twice in `nums`.
