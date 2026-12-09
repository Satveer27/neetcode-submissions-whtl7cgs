class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) == 1:
            return 1


        hashMap = {}
        maximum = 0
        start = 0
        end = 0

        hashMap[s[end]] = 1

        while end < len(s):
            window_len = (end + 1) - start
            maximum_freq = 0
            for item in hashMap:
                if maximum_freq < hashMap[item]:
                    maximum_freq = hashMap[item]
            
            valid_window = window_len - maximum_freq

            if valid_window > k:
                hashMap[s[start]] -= 1
                if hashMap[s[start]] == 0:
                    hashMap.pop(s[start])
                start += 1

            new_window_len = (end + 1) - start
            if new_window_len > maximum:
                maximum = new_window_len


            end += 1

            if end != len(s):
                if s[end] not in hashMap:
                    hashMap[s[end]] = 1
                else:
                    hashMap[s[end]] +=1
                
            
        return maximum
