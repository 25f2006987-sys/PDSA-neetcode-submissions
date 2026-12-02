class Solution:
    def tribonacci(self, n: int) -> int:
        if n==0:
            return 0
        if n==1 or n==2:
            return 1
        L=[0,1,1]
        for i in range (3,n+1):
            L.append(L[-1]+L[-2]+L[-3])
        return L[-1]   