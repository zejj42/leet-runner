# 297. Serialize and Deserialize Binary Tree

<span class="badge hard">Hard</span> <span class="where">tree · First 75 · VIII · Heavy Lifting</span>

<https://leetcode.com/problems/serialize-and-deserialize-binary-tree/>

Write a class `Codec` that turns a binary tree into a string and back:

 - `serialize(root)` returns the tree as one string.
 - `deserialize(data)` gets such a string and returns the tree it stands for, with the same shape and the same values.

What the string looks like is up to you. Each of the two is called on a `Codec` of its own, so the string has to hold everything needed to build the tree again.

**Example 1:**

> **Input:** `root = [1,2,3,null,null,4,5]`  
> **Output:** `[1,2,3,null,null,4,5]`  

**Example 2:**

> **Input:** `root = []`  
> **Output:** `[]`  

**Constraints:**

 - The tree has between `0` and `10^4` nodes.
 - `-1000 <= Node.val <= 1000`
