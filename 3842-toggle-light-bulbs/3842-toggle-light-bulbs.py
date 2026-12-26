class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        c=[0]*100
        ans=[]
        for b in bulbs:
            if c[b-1]==0:
                c[b-1]=1
            else:
                c[b-1]=0
        for i in range(100):
            if c[i]==1:
                ans.append(i+1)
        return ans
        