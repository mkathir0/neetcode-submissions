class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st=set(nums)
        res=0
        for i in st:
            if(i-1) not in st:
                streak=1

                while(i+1) in st:
                    i+=1
                    streak+=1
                
                res=max(res,streak)
        
        return res