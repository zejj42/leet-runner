# 235. Lowest Common Ancestor of a Binary Search Tree

<span class="badge medium">Medium</span> <span class="where">bst · First 75 · I · Warm-Up</span>

<https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/>

You get the `root` of a binary search tree and two of its nodes, `p` and `q`.

Return the **lowest common ancestor** of `p` and `q`: the deepest node that has both of them in its subtree. A node counts as part of its own subtree, so the answer may be `p` or `q` itself.

`p` and `q` are nodes of the tree, not values, and so is what you return. The examples show each node by its value.

**Example 1:**

> **Input:** `root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 8`  
> **Output:** `6`  
> **Explanation:** 2 is on the left of 6 and 8 on the right.  

**Example 2:**

> **Input:** `root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 4`  
> **Output:** `2`  
> **Explanation:** 4 lies below 2, so 2 is the ancestor of both.  

**Example 3:**

> **Input:** `root = [2,1], p = 2, q = 1`  
> **Output:** `2`  

**Constraints:**

 - The tree has between `2` and `10^5` nodes.
 - `-10^9 <= Node.val <= 10^9`
 - No two nodes have the same value.
 - `p != q`, and both are in the tree.
