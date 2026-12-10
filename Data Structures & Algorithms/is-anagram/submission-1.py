class Solution:
    def isAnagram(self, s: str, t: str) -> bool:


        if len(s) != len(t):
            return False
        
        #compare sets of both str
        sset = s.split()
        tset = t.split()

        return set(s) == set(t)
        
        
        
        #while i < len(s):
            #both counters increment
            
        