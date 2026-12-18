class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        if len(s) <= 10:
            return []
        
        total_subs = (len(s) - 10) + 1

        subs = {}
        result = []
        for i in range(total_subs):
            sub = s[i:i+10]
            if sub not in subs:
                subs[sub] = 1
            else:
                subs[sub] += 1
                if subs[sub] == 2:
                    result.append(sub)

        return result
