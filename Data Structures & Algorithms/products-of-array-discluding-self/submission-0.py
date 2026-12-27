class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        ans=[0]*n
        left=[0]*n
        left[0]=1
        right=[0]*n
        right[n-1]=1
        for i in range(1,n):
            left[i]=left[i-1]*nums[i-1]
        for j in range(n-2,-1,-1):
            right[j]=right[j+1]*nums[j+1]
        
        for i in range(0,n):
            ans[i]=left[i]*right[i]

        return ans
        