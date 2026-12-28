class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1
        lit = list(accumulate(diff))
        ans = i = 0
        while i < n:
            if lit[i]:
                i += 1
            else:  
                ans += 1
                i += 3
        return ans