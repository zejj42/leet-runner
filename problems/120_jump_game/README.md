# 55. Jump Game

<span class="badge medium">Medium</span> <span class="where">dp · Beyond 75 · XIII · Keeping Rhythm</span>

<https://leetcode.com/problems/jump-game/>

You stand on the first position of an integer array `nums`. From position `i` you may move forward by any number of steps from `0` up to `nums[i]`.

Return `true` if the last position can be reached, and `false` if it cannot.

**Example 1:**

> **Input:** `nums = [2,3,1,1,4]`  
> **Output:** `true`  
> **Explanation:** Move `1` step, then `3` steps.  

**Example 2:**

> **Input:** `nums = [3,2,1,0,4]`  
> **Output:** `false`  
> **Explanation:** Every way forward ends on the `0` at index `3`.  

**Constraints:**

 - `1 <= nums.length <= 10^4`
 - `0 <= nums[i] <= 10^5`
