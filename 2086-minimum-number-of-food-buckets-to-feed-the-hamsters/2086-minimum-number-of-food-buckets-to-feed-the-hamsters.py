class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        l=list(hamsters)
        n=len(l)
        ans=0
        for i in range(n):
            if l[i]!='H':
                continue
            if (i>0 and l[i-1]=='B') or \
               (i<n-1 and l[i+1]=='B'):
                continue
            if i<n-1 and l[i+1]=='.':
                l[i+1]='B'
                ans+=1
            elif i>0 and l[i-1]=='.':
                l[i-1]='B'
                ans+=1
            else:
                return -1

        return ans