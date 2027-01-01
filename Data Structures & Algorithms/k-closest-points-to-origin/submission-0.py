import heapq
import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        m=len(points)
        heap=[]
        result=[]

        for i in range(m):
            x1=points[i][0]
            y1=points[i][1]
            ans=math.sqrt((x1-0)**2+(y1-0)**2)
            heapq.heappush(heap,(-ans,points[i]))

            if len(heap)>k:
                heapq.heappop(heap)

        while heap:
            result.append(heapq.heappop(heap)[1])
        return result

