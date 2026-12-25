# 285. Inorder Successor in BST

<span class="badge medium">Medium</span> <span class="where">bst · Beyond 75 · XIII · Keeping Rhythm</span>

<https://leetcode.com/problems/inorder-successor-in-bst/>

You get the `root` of a binary search tree, and `p`, one of its nodes.

Return the node that holds the next larger value after `p.val`: the smallest of all the values in the tree that are larger. If `p` has the largest value, return `null`.

`p` is the node itself, not its value, and the answer has to be a node of the tree too. The examples show nodes by their values.

**Example 1:**

> **Input:** `root = [2,1,3], p = 1`  
> **Output:** `2`  
> **Explanation:** After 1 comes 2.  

**Example 2:**

> **Input:** `root = [5,3,6,2,4,null,null,1], p = 6`  
> **Output:** `null`  
> **Explanation:** No value in the tree is larger than 6.  

**Constraints:**

 - The tree has `1` to `10^4` nodes.
 - `-10^5 <= Node.val <= 10^5`
 - All values in the tree differ.
