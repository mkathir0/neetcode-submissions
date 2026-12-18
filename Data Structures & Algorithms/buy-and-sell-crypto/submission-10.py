class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l=0
        maxi=0
        for r in range(len(prices)):
            ans=prices[r]-prices[l]

            if prices[r]<prices[l]:
                l=r
            
            maxi=max(ans,maxi)
        
        return maxi
