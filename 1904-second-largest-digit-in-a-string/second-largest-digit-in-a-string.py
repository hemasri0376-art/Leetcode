class Solution:
    def secondHighest(self, s: str) -> int:
        res=[]
        for i in s:
            if i.isnumeric():
                res.append(i)
        res=set(res)
        if len(res)<2:
            return -1
        else:
            return int(sorted(res)[-2])