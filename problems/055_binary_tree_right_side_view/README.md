# 199. Binary Tree Right Side View

<span class="badge medium">Medium</span> <span class="where">tree · First 75 · VI · Going Deeper</span>

<https://leetcode.com/problems/binary-tree-right-side-view/>

You get the `root` of a binary tree. Picture it viewed from the **right**, so that on each level only the rightmost node shows. Return the values of those nodes, from the top level to the bottom one.

**Example 1:**

> **Input:** `root = [1,2,3,null,5,null,4]`  
> **Output:** `[1,3,4]`  

**Example 2:**

> **Input:** `root = [1,2,3,4,null,null,null,5]`  
> **Output:** `[1,3,4,5]`  

**Example 3:**

> **Input:** `root = [1,null,3]`  
> **Output:** `[1,3]`  

**Example 4:**

> **Input:** `root = []`  
> **Output:** `[]`  

**Constraints:**

 - The tree has `0` to `100` nodes.
 - `-100 <= Node.val <= 100`
