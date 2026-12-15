from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result=defaultdict(list)

        for i in strs:
            res=tuple(sorted(i))
            result[res].append(i)
        
        return list(result.values())