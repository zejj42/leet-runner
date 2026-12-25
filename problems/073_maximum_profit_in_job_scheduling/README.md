# 1235. Maximum Profit in Job Scheduling

<span class="badge hard">Hard</span> <span class="where">binarySearch · First 75 · VIII · Heavy Lifting</span>

<https://leetcode.com/problems/maximum-profit-in-job-scheduling/>

There are some jobs on offer. Job `i` runs from time `startTime[i]` to time `endTime[i]` and pays `profit[i]`.

Pick jobs so that no two of them run at the same time, and return the largest total pay you can get. A job may begin at the very moment another one ends.

**Example 1:**

> **Input:** `startTime = [1,2,3,3], endTime = [3,4,5,6], profit = [50,10,40,70]`  
> **Output:** `120`  
> **Explanation:** The first and fourth jobs pay `50 + 70`.  

**Example 2:**

> **Input:** `startTime = [1,2,3,4,6], endTime = [3,5,10,6,9], profit = [20,20,100,70,60]`  
> **Output:** `150`  
> **Explanation:** The first, fourth and fifth jobs pay `20 + 70 + 60`.  

**Example 3:**

> **Input:** `startTime = [1,1,1], endTime = [2,3,4], profit = [5,6,4]`  
> **Output:** `6`  

**Constraints:**

 - `1 <= startTime.length == endTime.length == profit.length <= 5 * 10^4`
 - `1 <= startTime[i] < endTime[i] <= 10^9`
 - `1 <= profit[i] <= 10^4`
