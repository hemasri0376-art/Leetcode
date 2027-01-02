class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        maxi=""
        for i in range(len(number)):
            if number[i]==digit:
                res=number[:i]+number[i+1:]
                if res>maxi:
                    maxi=res
        return maxi            