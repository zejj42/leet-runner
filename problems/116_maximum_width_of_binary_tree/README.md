# 662. Maximum Width of Binary Tree

<span class="badge medium">Medium</span> <span class="where">tree · Beyond 75 · XIII · Keeping Rhythm</span>

<https://leetcode.com/problems/maximum-width-of-binary-tree/>

You get the `root` of a binary tree. The width of a level is the number of places from its leftmost node to its rightmost node, both included. Empty places between them count too, as they would if every level above were completely filled.

Return the largest width of any level. The answer fits in a signed 32-bit integer.

**Example 1:**

> **Input:** `root = [1,3,2,5,3,null,9]`  
> **Output:** `4`  
> **Explanation:** The third level spans four places: 5, 3, an empty one and 9.  

**Example 2:**

> **Input:** `root = [1,3,2,5,null,null,9,6,null,7]`  
> **Output:** `7`  
> **Explanation:** On the fourth level there are five empty places between 6 and 7.  

**Example 3:**

> **Input:** `root = [1,3,2,5]`  
> **Output:** `2`  
> **Explanation:** The second level holds 3 and 2.  


**Constraints:**

 - The tree has between `1` and `3000` nodes.
 - `-100 <= Node.val <= 100`
