class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n=0
        l=len(nums)
        for i in range(l):
            if nums[i]<0:
                n+=1
        n_e=1 if n%2==0 else 0
        a=[abs(x) for x in nums]
        s=sorted(a,reverse=True)
        
        if n_e==1:
            p=s[0]*s[1]
            return p* 10**5
        
        
        else:
            
            p=s[0]*s[1]
            return p* 10**5
         
        
        