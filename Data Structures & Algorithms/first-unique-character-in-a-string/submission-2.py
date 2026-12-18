class Solution:
    def firstUniqChar(self, s: str) -> int:
        hash_dict={}

        for ch in s:
            hash_dict[ch]=hash_dict.get(ch,0)+1
        
        for i,ch in enumerate(s):
            if hash_dict[ch] == 1:
                return i
            
        return -1




        