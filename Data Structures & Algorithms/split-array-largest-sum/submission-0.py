class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def suba(L,target):
            sum,pieces=0,1
            for num in L:
                if sum+num > target:
                    pieces+=1
                    sum=num
                else:
                    sum+=num
            return pieces
        l,r=max(nums),sum(nums)
        while l<=r:
            mid=(l+r)//2
            midv=suba(nums,mid)
            if midv>k:
                l=mid+1
            else:
                r=mid-1
        return l