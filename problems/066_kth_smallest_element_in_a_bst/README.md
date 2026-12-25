# 230. Kth Smallest Element in a BST

<span class="badge medium">Medium</span> <span class="where">bst · First 75 · VII · Rounding Out</span>

<https://leetcode.com/problems/kth-smallest-element-in-a-bst/>

`root` is the top node of a binary search tree, and `k` is a whole number.

Return the value that would stand in position `k` if all the values in the tree were listed from smallest to largest, counting from `1`.

**Example 1:**

> **Input:** `root = [3,1,4,null,2], k = 1`  
> **Output:** `1`  

**Example 2:**

> **Input:** `root = [5,3,6,2,4,null,null,1], k = 3`  
> **Output:** `3`  

**Constraints:**

 - The number of nodes in the tree is `n`.
 - `1 <= k <= n <= 10^4`
 - `0 <= Node.val <= 10^4`
