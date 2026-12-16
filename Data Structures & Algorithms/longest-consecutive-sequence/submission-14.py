class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set=set(nums)
        longest=0
        for i in nums_set:
            if(i-1)not in nums_set:
                curr=i
                streak=1

                while(curr+1) in nums_set:
                    curr+=1
                    streak+=1
            
                longest=max(longest,streak)
        
        return longest