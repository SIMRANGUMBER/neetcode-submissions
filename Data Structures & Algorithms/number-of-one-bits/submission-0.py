class Solution:
    def hammingWeight(self, n: int) -> int:
        result=""
        count =0
        while n >0:
            if n%2==1:
                result+="1"
            else:
                result+="0"
            n=n//2

        for i in result:
            if i == "1":
                count+=1
        return count

        
        