# 198. House Robber

<span class="badge medium">Medium</span> <span class="where">dp · Beyond 75 · X · Firmer Ground</span>

<https://leetcode.com/problems/house-robber/>

A row of houses each holds some money: `nums[i]` is the amount in house `i`. You pick which houses to take money from, but you may never pick two houses that stand next to each other.

Return the largest total you can collect.

**Example 1:**

> **Input:** `nums = [1,2,3,1]`  
> **Output:** `4`  
> **Explanation:** Take the first and third houses: `1 + 3`.  

**Example 2:**

> **Input:** `nums = [2,7,9,3,1]`  
> **Output:** `12`  
> **Explanation:** Take `2`, `9` and `1`.  

**Constraints:**

 - `1 <= nums.length <= 100`
 - `0 <= nums[i] <= 400`
