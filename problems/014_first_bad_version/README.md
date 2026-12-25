# 278. First Bad Version

<span class="badge easy">Easy</span> <span class="where">binarySearch · First 75 · II · Groundwork</span>

<https://leetcode.com/problems/first-bad-version/>

A product has versions numbered `1` to `n`. At some version a fault got in, and every version from that one on has it: they are all bad, and all the earlier ones are good.

`isBadVersion(version)` is defined for you and tells whether one version is bad. Return the number of the first bad version, calling `isBadVersion` as few times as you can.

`bad` in the examples is the answer that `isBadVersion` goes by. Your method is not given it.

**Example 1:**

> **Input:** `n = 5, bad = 4`  
> **Output:** `4`  
> **Explanation:** `isBadVersion(3)` is false and `isBadVersion(4)` is true.  

**Example 2:**

> **Input:** `n = 1, bad = 1`  
> **Output:** `1`  

**Constraints:**

 - `1 <= bad <= n <= 2^31 - 1`
