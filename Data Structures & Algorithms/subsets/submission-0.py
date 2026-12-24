class Solution:
    def solve(self,index,nums, ans,subset)-> List[List[int]]:
        if index >= len(nums):
            return ans.append(subset.copy())
        subset.append(nums[index])
        self.solve(index+1,nums,ans,subset)
        subset.pop()
        self.solve(index+1,nums,ans,subset)

    def subsets(self, nums: List[int]) -> List[List[int]]:
        length=len(nums)
        index=0
        ans = []
        subset = []
        self.solve(index,nums,ans,subset)
        return ans

        