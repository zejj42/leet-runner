# 98. Validate Binary Search Tree

<span class="badge medium">Medium</span> <span class="where">bst · First 75 · IV · Building Blocks</span>

<https://leetcode.com/problems/validate-binary-search-tree/>

You get the `root` of a binary tree. Return `true` if it is a proper binary search tree and `false` if it is not.

That means all of these hold at every node:

 - Each value in its left subtree is smaller than the node's value.
 - Each value in its right subtree is larger than the node's value.

Equal values break the rule.

**Example 1:**

> **Input:** `root = [2,1,3]`  
> **Output:** `true`  

**Example 2:**

> **Input:** `root = [5,1,4,null,null,3,6]`  
> **Output:** `false`  
> **Explanation:** The root holds 5, yet its right child holds 4.  

**Constraints:**

 - The tree has `1` to `10^4` nodes.
 - `-2^31 <= Node.val <= 2^31 - 1`
