class Solution:
    def firstOccurrence(self,nums: List[int], target: int) -> int:
        n= len(nums)
        lb=-1
        l=0
        h=n-1
        while l<=h:
            mid=l+(h-l)//2
            if (nums[mid] == target):
                lb=mid
                h=mid-1
            elif nums[mid] < target:
                l=mid+1
            else:
                h=mid-1
        return lb
    
    def lastOccurrence(self,nums: List[int], target: int) -> int:
        
        n= len(nums)
        ub=-1
        l=0
        h=n-1
        while l<=h:
            mid=l+(h-l)//2
            if nums[mid] == target:
                ub=mid
                l=mid+1
            elif nums[mid] < target:
                l=mid+1
            else:
                h=mid-1
        return ub

    def searchRange(self, nums: List[int], target: int) -> List[int]:
        # lower bound and upper bound

        lb= self.firstOccurrence(nums, target)
        ub= self.lastOccurrence(nums, target)

        return [lb,ub]
        