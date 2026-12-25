# 103. Binary Tree Zigzag Level Order Traversal

<span class="badge medium">Medium</span> <span class="where">tree · Beyond 75 · XIV · Deeper Still</span>

<https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/>

You get the `root` of a binary tree. Return its values level by level, one list for each level, from the top down.

The first level is read left to right, the second right to left, and the direction keeps switching on every level after that.

**Example 1:**

> **Input:** `root = [3,9,20,null,null,15,7]`  
> **Output:** `[[3],[20,9],[15,7]]`  

**Example 2:**

> **Input:** `root = [1]`  
> **Output:** `[[1]]`  

**Example 3:**

> **Input:** `root = []`  
> **Output:** `[]`  


**Constraints:**

 - The tree has between `0` and `2000` nodes.
 - `-100 <= Node.val <= 100`
