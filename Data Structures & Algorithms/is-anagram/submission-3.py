class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        scnt = {}
        tcnt = {}

        for i in range(len(s)):
            scnt[s[i]] = 1 + scnt.get(s[i], 0)
            tcnt[t[i]] = 1 + tcnt.get(t[i], 0)
        
        return scnt == tcnt