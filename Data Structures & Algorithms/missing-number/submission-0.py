class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        ansArray=[]
        count=0
        
        for i in nums:
            count+=1
        arrayNo=count
        for i in range(0,count):
            ansArray.append(i)
        
        for i in range(0,count):
            arrayNo=nums[i]^ansArray[i]^arrayNo
        
        return arrayNo
            
        