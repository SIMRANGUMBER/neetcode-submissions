class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        # lower bound chahiye -> kyunki hume chahiye nums[i] <= target 
        # -> i
        n = len(nums)
        lb= n
        l=0
        h=n-1
        while l <= h:
            mid = l+(h-l)//2
            if nums[mid] >= target:
                lb=mid
                h= mid-1
            else:
                l=mid+1
        
        return lb
        