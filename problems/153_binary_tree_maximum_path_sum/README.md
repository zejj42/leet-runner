# 124. Binary Tree Maximum Path Sum

<span class="badge hard">Hard</span> <span class="where">tree · Beyond 75 · XVIII · Heavy Lifting</span>

<https://leetcode.com/problems/binary-tree-maximum-path-sum/>

In a binary tree, a path is a chain of one or more nodes in which each neighbouring pair is joined by an edge, and no node is used twice. It does not have to include the root. Its sum is the total of its values.

Given the `root`, return the largest sum any path has.

**Example 1:**

> **Input:** `root = [1,2,3]`  
> **Output:** `6`  
> **Explanation:** The path 2, 1, 3 gives 6.  

**Example 2:**

> **Input:** `root = [-10,9,20,null,null,15,7]`  
> **Output:** `42`  
> **Explanation:** The path 15, 20, 7 gives 42.  


**Constraints:**

 - The tree has between `1` and `3 * 10^4` nodes.
 - `-1000 <= Node.val <= 1000`
