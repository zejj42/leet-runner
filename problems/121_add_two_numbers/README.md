# 2. Add Two Numbers

<span class="badge medium">Medium</span> <span class="where">linkedList · Beyond 75 · XIII · Keeping Rhythm</span>

<https://leetcode.com/problems/add-two-numbers/>

Two non-negative whole numbers are each given as a non-empty linked list, `l1` and `l2`. Every node holds one digit, and the digits run backwards: the head is the ones digit, the next node the tens, and so on.

Return the sum of the two numbers as a linked list written the same way.

**Example 1:**

> **Input:** `l1 = [2,4,3], l2 = [5,6,4]`  
> **Output:** `[7,0,8]`  
> **Explanation:** The numbers are 342 and 465, and they add up to 807.  

**Example 2:**

> **Input:** `l1 = [0], l2 = [0]`  
> **Output:** `[0]`  

**Example 3:**

> **Input:** `l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]`  
> **Output:** `[8,9,9,9,0,0,0,1]`  

**Constraints:**

 - Each list has between `1` and `100` nodes.
 - `0 <= Node.val <= 9`
 - Neither number has leading zeros, apart from the number `0` itself.
