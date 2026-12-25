# 39. Combination Sum

<span class="badge medium">Medium</span> <span class="where">array · First 75 · V · Finding Rhythm</span>

<https://leetcode.com/problems/combination-sum/>

You get a list of different integers, `candidates`, and an integer `target`. Find every combination of candidates that adds up to `target`.

A candidate may be used as many times as you like. Two combinations are the same when they use each number equally often, so list each one only once.

The combinations, and the numbers inside each one, may be returned in any order.

**Example 1:**

> **Input:** `candidates = [2,3,6,7], target = 7`  
> **Output:** `[[2,2,3],[7]]`  
> **Explanation:** Here `2` is used twice, and `7` reaches the target alone.  

**Example 2:**

> **Input:** `candidates = [2,3,5], target = 8`  
> **Output:** `[[2,2,2,2],[2,3,3],[3,5]]`  

**Example 3:**

> **Input:** `candidates = [2], target = 1`  
> **Output:** `[]`  
> **Explanation:** No combination adds up to `1`.  

**Constraints:**

 - `1 <= candidates.length <= 30`
 - `2 <= candidates[i] <= 40`
 - All values in `candidates` differ.
 - `1 <= target <= 40`
 - Every input has fewer than `150` combinations.
