class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedString=""
        res=[]
        for ele in strs:
            lenStr=len(ele)
            res.append(str(len(ele)) + "#" + ele)
        encodedString = "".join(res)
        return encodedString


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
        # 1. '#' ki position dhundho
            hash_idx = s.find("#", i)
            
            # 2. 'i' se '#' tak jo number likha hai, use length bana lo
            length = int(s[i : hash_idx])
            
            # 3. '#' ke turant baad se 'length' characters kaat kar list mein daal do
            start = hash_idx + 1
            end = start + length
            res.append(s[start : end])
            
            # 4. Ab seedha agle word par jump kar jao
            i = end
        return res