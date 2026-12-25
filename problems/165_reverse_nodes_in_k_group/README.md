# 25. Reverse Nodes in k-Group

<span class="badge hard">Hard</span> <span class="where">linkedList · Beyond 75 · XIX · Summit</span>

<https://leetcode.com/problems/reverse-nodes-in-k-group/>

You get the `head` of a linked list and a number `k`. Cut the list, starting at the front, into blocks of `k` nodes, turn each block around, and return the head of the result. The blocks themselves stay in their places.

If fewer than `k` nodes remain at the end, leave them as they are.

Move the nodes themselves: changing the value stored in a node is not allowed.

**Example 1:**

> **Input:** `head = [1,2,3,4,5], k = 2`  
> **Output:** `[2,1,4,3,5]`  

**Example 2:**

> **Input:** `head = [1,2,3,4,5], k = 3`  
> **Output:** `[3,2,1,4,5]`  

**Constraints:**

 - The list has `n` nodes.
 - `1 <= k <= n <= 5000`
 - `0 <= Node.val <= 1000`
