class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n=len(nums)
        maxi=0
        if n==0:
            return 0
        if n==1:
            return nums[0]
        for i in range (n):
            sum=0
            for j in range(i+1,n):
                sum=sum+nums[j]
                if sum>maxi:
                    maxi=sum
                
        return maxi
        