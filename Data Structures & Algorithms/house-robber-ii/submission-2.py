class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        if len(nums)==2:
            return max(nums)
        #if len(nums)==3:
        #    return max(nums[0]+nums[2], nums[1] )
        
        def rob1(L):
            n=len(L)
            amt=n*[0]
            amt[0]=L[0]
            amt[1]=max(L[0],L[1])
            for i in range(2,n):
                amt[i] = max(amt[i-1], L[i]+amt[i-2])
            return max(amt)
        n=len(nums)
        return max (rob1(nums[0:n-1]), rob1(nums[1:]))