import math
class Solution:
    def concatenatedBinary(self, n: int) -> int:
        ans=""
        m=1000000007
        for i in range(1,n+1):
            ans=ans+bin(i)[2:]
        return int(ans,2)%m    
