class Solution:
     def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t) :
            return False
        check = []
        for i in range (len(s)) :
            found = False
            for k in range(len(t)):
                if s[i] == t[k] and k not in check : 
                    found = True
                    check.append(k)
                    break
            if not found :
                    return False
        return True
        