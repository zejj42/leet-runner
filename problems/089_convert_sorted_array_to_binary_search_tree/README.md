# 108. Convert Sorted Array to Binary Search Tree

<span class="badge easy">Easy</span> <span class="where">bst · Beyond 75 · X · Firmer Ground</span>

<https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/>

You get a list of integers, `nums`, in increasing order. Build a binary search tree that holds exactly these values and is **height-balanced**, and return its root.

Height-balanced means that at every node, the heights of the left and right subtrees differ by at most one.

Often several such trees exist. **Any of them** is accepted.

**Example 1:**

> **Input:** `nums = [-10,-3,0,5,9]`  
> **Output:** `[0,-3,9,-10,null,5]`  
> **Explanation:** Another right answer is `[0,-10,5,null,-3,null,9]`.  

**Example 2:**

> **Input:** `nums = [1,3]`  
> **Output:** `[3,1]`  
> **Explanation:** `[1,null,3]` is right as well.  

**Constraints:**

 - `1 <= nums.length <= 10^4`
 - `-10^4 <= nums[i] <= 10^4`
 - `nums` is strictly increasing: no value appears twice.
