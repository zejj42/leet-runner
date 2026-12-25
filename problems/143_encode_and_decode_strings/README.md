# 271. Encode and Decode Strings

<span class="badge medium">Medium</span> <span class="where">string · Beyond 75 · XVI · Closing the Mediums</span>

<https://leetcode.com/problems/encode-and-decode-strings/>

Pack a list of strings into one string, in a form of your own choice, such that the list can be rebuilt from it.

 - `string encode(string[] strs)` returns one string that stands for the whole list `strs`.
 - `string[] decode(string s)` gets a string made by `encode` and returns the list it was made from.

The two are called on different `Codec` objects, so the string has to carry everything `decode` needs. The strings may contain any character at all, so whatever characters you use yourself may be in them too.

Do it by hand, without a ready-made way to turn a list into text such as `json`, `repr` or `eval`.

**Example 1:**

> **Input:** `strs = ["Hello","World"]`  
> **Output:** `["Hello","World"]`  
> **Explanation:** What `decode` makes of the encoded string is the same list again.  

**Example 2:**

> **Input:** `strs = [""]`  
> **Output:** `[""]`  
> **Explanation:** A list with one empty string is not an empty list.  

**Constraints:**

 - `1 <= strs.length <= 200`
 - `0 <= strs[i].length <= 200`
 - `strs[i]` may hold any of the `256` characters with codes `0` to `255`.
