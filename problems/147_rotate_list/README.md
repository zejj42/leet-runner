# 61. Rotate List

<span class="badge medium">Medium</span> <span class="where">linkedList · Beyond 75 · XVI · Closing the Mediums</span>

<https://leetcode.com/problems/rotate-list/>

You get the `head` of a linked list and a number `k`. Shift the list to the right `k` times and return the new head.

One shift takes the last node off the end and puts it at the front.

**Example 1:**

> **Input:** `head = [1,2,3,4,5], k = 2`  
> **Output:** `[4,5,1,2,3]`  

**Example 2:**

> **Input:** `head = [0,1,2], k = 4`  
> **Output:** `[2,0,1]`  
> **Explanation:** Four shifts of three nodes leave the same list as one shift.  

**Constraints:**

 - The list has between `0` and `500` nodes.
 - `-100 <= Node.val <= 100`
 - `0 <= k <= 2 * 10^9`
