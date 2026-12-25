# 572. Subtree of Another Tree

<span class="badge easy">Easy</span> <span class="where">tree · Beyond 75 · X · Firmer Ground</span>

<https://leetcode.com/problems/subtree-of-another-tree/>

Two binary trees are given: `root`, and a second one called `subRoot`. Answer `true` if some node of `root`, taken together with everything below it, is an exact copy of `subRoot` in shape and values. Otherwise the answer is `false`.

The whole of `root` counts as one of those choices.

**Example 1:**

> **Input:** `root = [3,4,5,1,2], subRoot = [4,1,2]`  
> **Output:** `true`  

**Example 2:**

> **Input:** `root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2]`  
> **Output:** `false`  


**Constraints:**

 - `root` has between `1` and `2000` nodes.
 - `subRoot` has between `1` and `1000` nodes.
 - `-10^4 <= root.val <= 10^4`
 - `-10^4 <= subRoot.val <= 10^4`
