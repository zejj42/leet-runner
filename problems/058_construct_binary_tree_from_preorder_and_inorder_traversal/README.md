# 105. Construct Binary Tree from Preorder and Inorder Traversal

<span class="badge medium">Medium</span> <span class="where">tree · First 75 · VII · Rounding Out</span>

<https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/>

A binary tree with no repeated values was written out twice: `preorder` lists each node before its left and then right subtree, and `inorder` lists the left subtree, then the node, then the right subtree.

Rebuild that tree and return its root. Results are written level by level, with `null` for a missing child.

**Example 1:**

> **Input:** `preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]`  
> **Output:** `[3,9,20,null,null,15,7]`  

**Example 2:**

> **Input:** `preorder = [-1], inorder = [-1]`  
> **Output:** `[-1]`  

**Constraints:**

 - `1 <= preorder.length <= 3000`
 - `inorder.length == preorder.length`
 - `-3000 <= preorder[i], inorder[i] <= 3000`
 - The values are all different, and both lists hold the same ones.
 - The two lists are always the preorder and inorder of one tree.
