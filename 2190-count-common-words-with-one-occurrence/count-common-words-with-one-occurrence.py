class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        freq1={}
        for i in words1:
            freq1[i]=freq1.get(i,0)+1
        freq2={}
        for i in words2:
            freq2[i]=freq2.get(i,0)+1
        c=0
        for w, count in freq1.items():
            if count==1 and freq2.get(w,0)==1:
                c+=1
        return c        