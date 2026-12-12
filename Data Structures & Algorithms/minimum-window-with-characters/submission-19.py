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
        need = len(t_set)
        formed = 0 
        shortest = None

        while end < len(s):
            if s[end] in s_set:
                s_set[s[end]] += 1
            else:
                s_set[s[end]] = 1

            if s[end] in t_set and s_set[s[end]] == t_set[s[end]]:
                formed += 1
            
            while formed == need:
                if shortest is None:
                    shortest = end - start + 1
                    best_end = end
                    best_start = start
                elif shortest > end - start + 1:
                    shortest = end - start + 1
                    best_end = end
                    best_start = start
                

                if s[start] in t_set and s_set[s[start]] == t_set[s[start]]:
                    formed -= 1

                s_set[s[start]] -= 1
                if s_set[s[start]] == 0:
                    s_set.pop(s[start])

                start += 1

            end += 1
            
        
        if shortest is None:
            return ""
        else:
            return s[best_start:best_end+1]





        