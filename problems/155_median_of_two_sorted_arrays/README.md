# 4. Median of Two Sorted Arrays

<span class="badge hard">Hard</span> <span class="where">binarySearch · Beyond 75 · XVIII · Heavy Lifting</span>

<https://leetcode.com/problems/median-of-two-sorted-arrays/>

You get two lists of integers, `nums1` and `nums2`, each sorted from smallest to largest. Return the **median** of all their values taken together.

The median is the middle value in sorted order, or the average of the two middle values when the total count is even.

The running time may grow only with the logarithm of `m + n`, where `m` and `n` are the two lengths.

**Example 1:**

> **Input:** `nums1 = [1,3], nums2 = [2]`  
> **Output:** `2.00000`  
> **Explanation:** Together they read `[1,2,3]`.  

**Example 2:**

> **Input:** `nums1 = [1,2], nums2 = [3,4]`  
> **Output:** `2.50000`  
> **Explanation:** The middle values of `[1,2,3,4]` are 2 and 3.  

**Constraints:**

 - `nums1.length == m`
 - `nums2.length == n`
 - `0 <= m <= 1000`
 - `0 <= n <= 1000`
 - `1 <= m + n <= 2000`
 - `-10^6 <= nums1[i], nums2[i] <= 10^6`
