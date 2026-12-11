class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        
        t_set = {}

        for i in t:
            if i in t_set:
                t_set[i] += 1
            else:
                t_set[i] = 1

        s_set = {}
        start = 0
        end = 0
        best_end = None
        best_start = None
        shortest = None

        while end < len(s) or start < end:
            if start == end and s[end] not in t_set:
                end += 1
                start += 1

            elif start == end and s[end] in t_set:
                while end != len(s):
                    if s[end] in s_set:
                        s_set[s[end]] += 1
                    else:
                        s_set[s[end]] = 1
                    
                    isValid = True
                    for i in t_set:
                        if i not in s_set:
                            isValid = False
                        elif s_set[i] < t_set[i]:
                            isValid = False
                    
                    if isValid:
                        if shortest is None:
                            shortest = end - start + 1
                            best_start = start
                            best_end = end
                        elif shortest > end - start + 1:
                            shortest = end - start + 1
                            best_start = start
                            best_end = end
                        end += 1
                        break
                    
                    end += 1
            else:
                isValid = True
                for i in t_set:
                    if i not in s_set:
                        isValid = False
                    elif s_set[i] < t_set[i]:
                        isValid = False
                    
                if isValid:
                    if shortest is None:
                        shortest = end - start
                        best_start = start
                        best_end = (end-1)
                    elif shortest > end - start:
                        shortest = end - start
                        best_start = start
                        best_end = (end-1)
                    
                    s_set[s[start]] -= 1

                    if s_set[s[start]] == 0:
                        s_set.pop(s[start])

                    start += 1
                else:
                    if end == len(s):
                        break
                    
                    if s[end] in s_set:
                        s_set[s[end]] += 1
                    else:
                        s_set[s[end]] = 1
                    
                    end += 1
                

        if shortest is not None:           
            return s[best_start:best_end+1]
        else:
            return ""

                    

