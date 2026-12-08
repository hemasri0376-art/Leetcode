def reverse(n):
    l=len(str(n))
    ans=0
    for i in range(l):
        r=n%10
        ans=ans*10+r
        n=n//10
    return ans    
class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        n=len(nums)
        nums=set(nums)
        for i in nums:
            if reverse(i) not in nums:
                return i
        return -1        
