# 113. Path Sum II

<span class="badge medium">Medium</span> <span class="where">tree · Beyond 75 · XII · Building Higher</span>

<https://leetcode.com/problems/path-sum-ii/>

A binary tree is given by its `root`, along with a number `targetSum`. Find every path that starts at the root, ends at a leaf (a node without children) and has values adding up to `targetSum`.

Return each such path as the list of its values, from the root down. The paths themselves may be listed in any order.

**Example 1:**

> **Input:** `root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22`  
> **Output:** `[[5,4,11,2],[5,8,4,5]]`  
> **Explanation:** Both listed paths add up to 22.  

**Example 2:**

> **Input:** `root = [1,2,3], targetSum = 5`  
> **Output:** `[]`  

**Example 3:**

> **Input:** `root = [1,2], targetSum = 0`  
> **Output:** `[]`  


**Constraints:**

 - The tree has between `0` and `5000` nodes.
 - `-1000 <= Node.val <= 1000`
 - `-1000 <= targetSum <= 1000`
