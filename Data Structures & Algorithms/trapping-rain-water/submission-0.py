class Solution:
    def trap(self, height: List[int]) -> int:
        n, l = len(height), 0
        r, q = n - 1, 0
        left_max, right_max = 0, 0
        while l < r:
            if height[l] < height[r]:
                if height[l] >= left_max:
                    left_max = height[l]
                else:
                    q += left_max - height[l]
                l += 1
            else:
                if height[r] >= right_max:
                    right_max = height[r]
                else:
                    q += right_max - height[r]
                r -= 1
        return q
