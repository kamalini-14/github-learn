class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        import math
        lcmab=math.lcm(a,b)
        lcmbc=math.lcm(b,c)
        lcmac=math.lcm(a,c)
        lcmabc=math.lcm(a,b,c)
        def count(x):
            res=(x//a)+(x//b)+(x//c)-(x//lcmab)-(x//lcmbc)-(x//lcmac)+(x//lcmabc)
            return res
        l=1
        h=n*(min(a,b,c))
        while l<h:
            mid=(l+h)//2
            if count(mid)<n:
                l=mid+1
            else:
                h=mid
        return l