# 127. Word Ladder

<span class="badge hard">Hard</span> <span class="where">graph · First 75 · VIII · Heavy Lifting</span>

<https://leetcode.com/problems/word-ladder/>

You get two words, `beginWord` and `endWord`, and a list of allowed words, `wordList`.

A ladder starts at `beginWord` and ends at `endWord`. Each step changes exactly one letter, and every word you step to must be in `wordList`. The starting word does not have to be in it.

Return how many words the shortest ladder has, counting both ends. If there is no ladder, return `0`.

**Example 1:**

> **Input:** `beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]`  
> **Output:** `5`  
> **Explanation:** One such ladder is "hit", "hot", "dot", "dog", "cog".  

**Example 2:**

> **Input:** `beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log"]`  
> **Output:** `0`  
> **Explanation:** The word "cog" is not in the list.  

**Constraints:**

 - `1 <= beginWord.length <= 10`
 - `endWord.length == beginWord.length`
 - `1 <= wordList.length <= 5000`
 - `wordList[i].length == beginWord.length`
 - All words consist of lowercase English letters.
 - `beginWord != endWord`
 - All words in `wordList` differ.
