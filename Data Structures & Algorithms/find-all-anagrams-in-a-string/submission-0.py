class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p) > len(s):
            return []

        result = []

        p_map = {}
        for i in p:
            if i not in p_map:
                p_map[i] = 1
            else:
                p_map[i] += 1

        start = 0
        end = 0
        s_map = {}
        formed = 0
        
        while end < len(s):
            if s[end] not in s_map:
                s_map[s[end]] = 1
            else:
                s_map[s[end]] += 1
    
            if (end - start) + 1 == len(p):
                isValid = True
                for i in p_map:
                    if i in s_map:
                        if p_map[i] != s_map[i]:
                            isValid = False
                            break
                    else:
                        isValid = False
                        break
                
                if isValid:
                    result.append(start)
                
                s_map[s[start]] -= 1

                if s_map[s[start]] <= 0:
                    s_map.pop(s[start])

                start += 1

            end += 1

        return result


