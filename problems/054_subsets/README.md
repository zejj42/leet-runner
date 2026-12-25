# 78. Subsets

<span class="badge medium">Medium</span> <span class="where">recursion · First 75 · VI · Going Deeper</span>

<https://leetcode.com/problems/subsets/>

You get a list of different integers, `nums`. Return every subset that can be picked from it, including the empty one and the whole list.

Each subset must appear exactly once. The subsets, and the numbers inside each one, may be in any order.

**Example 1:**

> **Input:** `nums = [1,2,3]`  
> **Output:** `[[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]`  

**Example 2:**

> **Input:** `nums = [0]`  
> **Output:** `[[],[0]]`  

**Constraints:**

 - `1 <= nums.length <= 10`
 - `-10 <= nums[i] <= 10`
 - All values in `nums` differ.
