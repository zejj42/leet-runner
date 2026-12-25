# 437. Path Sum III

<span class="badge medium">Medium</span> <span class="where">tree · Beyond 75 · XV · Filling In</span>

<https://leetcode.com/problems/path-sum-iii/>

A binary tree is given by its `root`, along with a number `targetSum`. Count the downward paths whose values add up to `targetSum`.

A downward path begins at any node and moves only from a node to one of its children. It may stop at any node, and a single node is a path too.

**Example 1:**

> **Input:** `root = [10,5,-3,3,2,null,11,3,-2,null,1], targetSum = 8`  
> **Output:** `3`  

**Example 2:**

> **Input:** `root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22`  
> **Output:** `3`  


**Constraints:**

 - The tree has between `0` and `1000` nodes.
 - `-10^9 <= Node.val <= 10^9`
 - `-1000 <= targetSum <= 1000`
