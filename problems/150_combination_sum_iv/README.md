# 377. Combination Sum IV

<span class="badge medium">Medium</span> <span class="where">dp · Beyond 75 · XVI · Closing the Mediums</span>

<https://leetcode.com/problems/combination-sum-iv/>

You get an array of **different** integers, `nums`, and an integer `target`. Count the sequences made of values from `nums` whose sum is exactly `target`. A value may be used any number of times.

Order matters: the same values in another order make another sequence. Return the count, which fits in a **32-bit** integer.

**Example 1:**

> **Input:** `nums = [1,2,3], target = 4`  
> **Output:** `7`  
> **Explanation:** There are seven, among them `(1,1,2)`, `(2,1,1)` and `(3,1)`.  

**Example 2:**

> **Input:** `nums = [9], target = 3`  
> **Output:** `0`  

**Constraints:**

 - `1 <= nums.length <= 200`
 - `1 <= nums[i] <= 1000`
 - All values in `nums` are **unique**.
 - `1 <= target <= 1000`
