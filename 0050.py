# Longest Substring with All 1's

class Solution:
    def longestSubstring(self, s: str) -> int:
        # code here
        max_len = 0
        current_len = 0
        for ch in s:
            if ch == '1':
                current_len += 1
                if current_len > max_len:
                    max_len = current_len
            else:
                current_len = 0
        return max_len
