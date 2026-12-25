# 253. Meeting Rooms II

<span class="badge medium">Medium</span> <span class="where">array · Beyond 75 · XV · Filling In</span>

<https://leetcode.com/problems/meeting-rooms-ii/>

`intervals` lists the meetings of one day. Meeting `[start, end]` takes up a room from time `start` until time `end`.

A room holds one meeting at a time. It is free again at the moment a meeting ends, so another one may start there at that same time.

Return the smallest number of rooms in which all the meetings can take place.

**Example 1:**

> **Input:** `intervals = [[0,30],[5,10],[15,20]]`  
> **Output:** `2`  
> **Explanation:** The long meeting has a room to itself, and the short ones share the other.  

**Example 2:**

> **Input:** `intervals = [[7,10],[2,4]]`  
> **Output:** `1`  

**Constraints:**

 - `1 <= intervals.length <= 10^4`
 - `0 <= start < end <= 10^6`
