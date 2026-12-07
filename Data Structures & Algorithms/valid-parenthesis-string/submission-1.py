class Solution:
    def checkValidString(self, s: str) -> bool:
        minl = maxl = 0
        for c in s:
            if c == '(':
                minl += 1
                maxl += 1
            elif c == ')':
                maxl -= 1
                minl -= 1
            
                if maxl < 0: return False
            else:
                minl -= 1
                maxl += 1
            minl = max(0, minl)
        return minl == 0
