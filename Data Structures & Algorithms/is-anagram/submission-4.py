from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # a = set(s.strip())
        # b = set(t.strip())
        
        # if a == b and len(s) == len(t):
        #     return True
        # else:
        #     return False
        return Counter(s) == Counter(t)