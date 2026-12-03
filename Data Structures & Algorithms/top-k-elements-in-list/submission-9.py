import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap={}
        heap=[]
        result=[]
        for i in nums:
            hmap[i]=hmap.get(i,0)+1
        
        for i,n in hmap.items():
            heapq.heappush(heap,(n,i))

            if len(heap)>k:
                heapq.heappop(heap)

        for i in range(k):
            result.append(heapq.heappop(heap)[1])

        return result