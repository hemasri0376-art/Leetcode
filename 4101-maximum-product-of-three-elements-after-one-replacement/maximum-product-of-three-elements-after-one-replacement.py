class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        prod1=nums[-1]*nums[-2]
        prod2=nums[0]*nums[1]
        prod3=nums[0]*nums[-1]*(-10**5)
        if prod1<0:
            prod1=prod1*(-10**5)
        else:
            prod1=prod1*10**5
        if prod2<0:
            prod2=prod2*(-10**5)
        else:
            prod2=prod2*10**5
        return max(prod1,prod2,prod3)    
                    
