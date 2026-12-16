from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        st=defaultdict(list)

        for i in strs:
            res="".join(sorted(i))
            st[res].append(i)
        
        return list(st.values())