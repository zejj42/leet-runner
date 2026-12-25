# 328. Odd Even Linked List

<span class="badge medium">Medium</span> <span class="where">linkedList · Beyond 75 · XII · Building Higher</span>

<https://leetcode.com/problems/odd-even-linked-list/>

You get the `head` of a singly linked list. Rearrange its nodes so that all those in odd positions come first, followed by all those in even positions, and return the new head.

Positions are counted from `1`, so the first node is odd and the second is even. Values play no part in this. Inside each of the two groups the nodes stay in the order they had.

Your solution must use only a constant amount of extra space and take time linear in the number of nodes.

**Example 1:**

> **Input:** `head = [1,2,3,4,5]`  
> **Output:** `[1,3,5,2,4]`  

**Example 2:**

> **Input:** `head = [2,1,3,5,6,4,7]`  
> **Output:** `[2,3,6,7,1,5,4]`  

**Constraints:**

 - The list has between `0` and `10^4` nodes.
 - `-10^6 <= Node.val <= 10^6`
