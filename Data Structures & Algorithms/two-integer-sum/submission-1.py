class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sum_dict={}

        for i,num in enumerate(nums):
            complement= target - num
            if complement in sum_dict:
                return [sum_dict[complement],i ]           
            else:
                sum_dict[num]=i