# 876. Middle of the Linked List

<span class="badge easy">Easy</span> <span class="where">linkedList · First 75 · II · Groundwork</span>

<https://leetcode.com/problems/middle-of-the-linked-list/>

`head` is the first node of a singly linked list. Find the node halfway along it and return that node.

A list of even length has two middle nodes: return the **later** one.

**Example 1:**

> **Input:** `head = [1,2,3,4,5]`  
> **Output:** `[3,4,5]`  
> **Explanation:** The third of five nodes is the middle one.  

**Example 2:**

> **Input:** `head = [1,2,3,4,5,6]`  
> **Output:** `[4,5,6]`  
> **Explanation:** The middle nodes hold 3 and 4, and the later one is returned.  

**Constraints:**

 - The list has from `1` to `100` nodes.
 - `1 <= Node.val <= 100`
