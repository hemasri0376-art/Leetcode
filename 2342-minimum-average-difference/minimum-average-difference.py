class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        total=sum(nums)
        left=0
        right=0
        ans_idx=0
        mini=float('inf')
        for i in range(n):
            left+=nums[i]
            right=total-left
            l_a=left//(i+1)
            r_a=r_a=0 if i==n-1 else right//(n-i-1)
            diff=abs(l_a-r_a)
            if diff<mini:
                mini=diff
                ans_idx=i
        return ans_idx        