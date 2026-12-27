class Solution:
    def trafficSignal(self, t: int) -> str:
        if t==0:
            return "Green"
        elif t==30:
            return "Orange" 
        elif t<=90 and t>30:
            return "Red"
        else:
            return "Invalid"           