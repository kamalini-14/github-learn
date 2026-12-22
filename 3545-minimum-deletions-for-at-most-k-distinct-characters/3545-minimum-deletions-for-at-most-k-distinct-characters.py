class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for i in s:
            d[i]=s.count(i)
        val = dict(sorted(d.items(), key=lambda pair: pair[1], reverse= True))
        if len(d)-k<=0:
            return 0
        c=0
        while val:
            a=val.popitem()
            c+=a[1]
            if len(val)<=k:
                return c
        