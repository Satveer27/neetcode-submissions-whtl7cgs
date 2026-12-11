class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        
        s1_map = {}

        for i in s1:
            if i in s1_map:
                s1_map[i] += 1
            else:
                s1_map[i] = 1
        
        s2_map = {}
        start = 0
        end = 0

        while end != (len(s2) + 1):
            # hashmap comparison
            isValid = True
            for i in s1_map:
                if i in s2_map:
                    if s1_map[i] != s2_map[i]:
                        isValid = False
                else:
                    isValid = False
            
            if isValid and len(s2_map) !=0:
                return True

            if end-start >= len(s1):
                s2_map[s2[start]] -= 1
                if s2_map[s2[start]] <= 0:
                    s2_map.pop(s2[start])

                start += 1
            
            if end < len(s2):
                if s2[end] not in s2_map:
                    s2_map[s2[end]] = 1
                else:
                    s2_map[s2[end]] += 1

            end += 1
                
        
        return False