class Solution:
    def rob(self, nums: List[int]) -> int:
        
        if len(nums)==1:
            return nums[0]
        amt=[nums[0],max(nums[0],nums[1])]
        if len(nums)==2:
            return max(nums[0],nums[1])
        for i in range(2, len(nums)):
            amt.append(max(amt[i-1],nums[i]+amt[i-2]))
        return max(amt)