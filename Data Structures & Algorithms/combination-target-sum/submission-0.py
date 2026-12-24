class Solution:
    def solve(self,index,total,ans,subset,target,nums)->List[List[int]]:
        if total == target:
            ans.append(subset.copy())
            return
        elif total > target:
            return
        if index >= len(nums):
            return
        subset.append(nums[index])
        totalSum=total+nums[index]
        self.solve(index,totalSum,ans,subset,target,nums)
        e=subset.pop()
        totalSum-=e
        self.solve(index+1,totalSum,ans,subset,target,nums)



    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans=[]
        subset=[]
        total=0
        index=0
        self.solve(index,total,ans,subset,target,nums)
        return ans