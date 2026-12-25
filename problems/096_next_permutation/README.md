# 31. Next Permutation

<span class="badge medium">Medium</span> <span class="where">recursion · Beyond 75 · X · Firmer Ground</span>

<https://leetcode.com/problems/next-permutation/>

Take all the distinct orderings of the values in `nums` and line them up from smallest to largest, comparing them position by position as words are compared in a dictionary.

Change `nums` into the ordering that comes right after its current one. If it is already the last one, change it into the first one, which has the values in ascending order.

Change the list **in place**, using only a constant amount of extra memory. Nothing is returned.

**Example 1:**

> **Input:** `nums = [1,2,3]`  
> **Output:** `[1,3,2]`  

**Example 2:**

> **Input:** `nums = [3,2,1]`  
> **Output:** `[1,2,3]`  
> **Explanation:** There is no later ordering, so it starts over.  

**Example 3:**

> **Input:** `nums = [1,1,5]`  
> **Output:** `[1,5,1]`  

**Constraints:**

 - `1 <= nums.length <= 100`
 - `0 <= nums[i] <= 100`
