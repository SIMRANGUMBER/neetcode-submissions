class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        DuplicateList = {};
        for num in nums:
            if num in DuplicateList:
                DuplicateList[num]+=1
            else:
                DuplicateList[num] =1
            
        for key,value in DuplicateList.items():
            if value >= 2:
                return True
        
        return False
        