# 236. Lowest Common Ancestor of a Binary Tree

<span class="badge medium">Medium</span> <span class="where">tree · First 75 · V · Finding Rhythm</span>

<https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/>

You get the `root` of a binary tree and two of its nodes, `p` and `q`. The values are in no particular order.

Return the **lowest common ancestor** of `p` and `q`: the deepest node that has both of them in its subtree. A node counts as part of its own subtree, so the answer may be `p` or `q` itself.

`p` and `q` are nodes of the tree, not values, and so is what you return. The examples show each node by its value.

**Example 1:**

> **Input:** `root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1`  
> **Output:** `3`  
> **Explanation:** 5 and 1 are the two children of 3.  

**Example 2:**

> **Input:** `root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 4`  
> **Output:** `5`  
> **Explanation:** 4 lies below 5, so 5 is the ancestor of both.  

**Example 3:**

> **Input:** `root = [1,2], p = 1, q = 2`  
> **Output:** `1`  

**Constraints:**

 - The tree has between `2` and `10^5` nodes.
 - `-10^9 <= Node.val <= 10^9`
 - No two nodes have the same value.
 - `p != q`, and both are in the tree.
