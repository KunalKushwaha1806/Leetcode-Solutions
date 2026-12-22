import heapq
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        heap=list(Counter(s).values())
        heapq.heapify(heap)
        ans=0
        while len(heap)>k:
            ans+=heapq.heappop(heap)
        return ans