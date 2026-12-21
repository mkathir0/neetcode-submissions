class Solution:
    def search(self, nums: List[int], target: int) -> int:
        try:
            mins= nums.index(target)
            return mins
        
        except:

            return -1
        
        