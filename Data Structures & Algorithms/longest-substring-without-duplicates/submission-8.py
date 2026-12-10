class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0

        start = 0
        end = 1
        hashmap = {s[start] : start}
        longest_substring = 1

        while end != len(s):
            if s[end] in hashmap:
                idx = hashmap[s[end]]
                while start <= idx and start < end:
                    hashmap.pop(s[start])
                    start += 1
            
            hashmap[s[end]] = end
            if len(hashmap) > longest_substring:
                longest_substring = len(hashmap)
            
            end += 1

        return longest_substring


