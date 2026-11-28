class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        ms=0
        for i in items:
            ms=max(i[0],ms)
        fact=[0]*(ms+1)
        for i in items:
            f=i[0]
            for j in range(1,ms+1):
                if f%j==0:
                    fact[j]+=1
        dp=[0]*(budget+1)
        for  it in items:
            f=it[0]
            p=it[1]
            ndp=dp[:]
            for i in range(budget,p-1,-1):
                ndp[i]=max(ndp[i],dp[i-p]+fact[f])
            for j in range(p,budget+1):
                ndp[j]=max(ndp[j],ndp[j-p]+1)
            dp=ndp
        return max(dp)