class Solution:
    def countSingleOneBits(self, n:int)-> int:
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

    def countBits(self, n: int) -> List[int]:
        count =0
        for i in range(0,n):
            count+=1
        ans=[]
        for i in range(0,count+1):
            ans.append(self.countSingleOneBits(i))
        
        return ans
        
        
        