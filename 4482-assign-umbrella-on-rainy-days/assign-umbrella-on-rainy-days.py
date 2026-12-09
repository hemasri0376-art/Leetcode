class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        ac=0
        bc=0
        res=[]
        n=len(rain)
        for i in range(n):
            if i<=n-2 and rain[i]==rain[i+1]==1 and ac<=bc :
                res.append("Alice")
                ac+=1
            elif rain[i]==1 :
                res.append("Bob")
                bc+=1
            else:
                res.append("None")    
        return res