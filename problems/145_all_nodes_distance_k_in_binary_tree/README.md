# 863. All Nodes Distance K in Binary Tree

<span class="badge medium">Medium</span> <span class="where">tree · Beyond 75 · XVI · Closing the Mediums</span>

<https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/>

You get the `root` of a binary tree, one of its nodes, `target`, and a number `k`.

The distance between two nodes is the number of edges on the path that joins them, and that path may go up as well as down.

Return the values of all nodes at distance exactly `k` from `target`, in **any order**. `target` is the node itself, not its value; the examples show it by its value.

**Example 1:**

> **Input:** `root = [3,5,1,6,2,0,8,null,null,7,4], target = 5, k = 2`  
> **Output:** `[7,4,1]`  
> **Explanation:** 7 and 4 are two edges below node 5. Node 1 is reached through the root.  

**Example 2:**

> **Input:** `root = [1], target = 1, k = 3`  
> **Output:** `[]`  

**Constraints:**

 - The tree has `1` to `500` nodes.
 - `0 <= Node.val <= 500`
 - All values in the tree differ.
 - `target` is a node of the tree.
 - `0 <= k <= 1000`
