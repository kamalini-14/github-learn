class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for i in s:
            if i.isdigit() and int(i) not in a:
                a.append(int(i))
        a=sorted(a)
        if len(a)>1: 
            return a[-2]
        else:
            return -1