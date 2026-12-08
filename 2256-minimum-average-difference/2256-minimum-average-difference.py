class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        ans=float('inf')
        idx=0
        s=sum(nums)
        pre=0
        if n==1:
            return 0
        for i in range(n):
            pre+=nums[i]
            s-=nums[i]
            right_avg=s//(n-i-1) if n-i-1>0 else 0
            diff=abs(pre//(i+1)-right_avg)
            if diff<ans:
                ans=diff
                idx=i
        return idx