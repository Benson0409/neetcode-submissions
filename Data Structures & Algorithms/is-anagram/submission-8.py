class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sc = sorted(s)
        tc = sorted(t)

        if len(sc) != len(tc):
            return False

        for i in range(len(sc)):
            if sc[i] != tc[i] :
                return False
        return True 

        