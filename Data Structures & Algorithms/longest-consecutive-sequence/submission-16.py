class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st=set(nums)
        res=0
        for i in st:
            if(i-1) not in st:
                curr=i
                streak=1

                while(curr+1) in st:
                    curr+=1
                    streak+=1
                
                res=max(res,streak)
        
        return res