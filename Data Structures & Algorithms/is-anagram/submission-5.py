import string
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        s_count = dict.fromkeys(string.ascii_lowercase, 0)
        t_count = dict.fromkeys(string.ascii_lowercase, 0)

        for i in range(len(s)):
            s_count[s[i]] +=1
            t_count[t[i]] +=1
        
        return s_count==t_count


        