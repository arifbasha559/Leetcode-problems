class Solution:
    def balancedSplits(self, s: str, queries: list[str]) -> list[int]:
        n = len(s)
        if n<2:
            return [-1]*len(queries)
        f=[-1]*26
        l=[-1]*26
        for i,ch in enumerate(s):
            c=ord(ch)-97
            if f[c]==-1:
                f[c]=i
            l[c]=i
        ets=[]
        for c in range(26):
            if f[c]!=-1:
                if f[c]<=n-2:
                    ets.append((f[c],c))
                if l[c]<=n-2:
                    ets.append((l[c],c))
        ets.sort()
        memo={}
        ans=[]
        m=len(ets)
        for q in queries:
            if q in memo:
                ans.append(memo[q])
                continue
            lo=ord(q[0])-97
            hi=ord(q[1])-97

            dif=-sum(1 for c in range(lo,hi+1) if f[c]!=-1)
            if dif==0:
                res=0
            else:
                res=-1
                k=0
                while k<m:
                    id=ets[k][0]
                    while k<m and ets[k][0]==id:
                        if  lo <=ets[k][1]<=hi:
                            dif+=1
                        k+=1
                    if dif==0:
                        res=id
                        break
                    
                    if dif>0:
                        break
            memo[q]=res
            ans.append(res)
        return ans



                    