import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap=Counter(nums)
        heap=[]
        result=[]
        
        for i,n in hmap.items():
            heapq.heappush(heap,(n,i))

            if len(heap)>k:
                heapq.heappop(heap)

        for i in range(k):
            result.append(heapq.heappop(heap)[1])

        return result