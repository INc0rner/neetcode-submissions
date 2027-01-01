class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        right = 0
        left = 0
        maxlen = 0
        for right, ch in enumerate(s):
            if ch in seen and seen[ch] >= left:
                left = seen[ch] + 1
            seen[ch] = right 
            maxlen = max(maxlen, right - left + 1)
        return maxlen