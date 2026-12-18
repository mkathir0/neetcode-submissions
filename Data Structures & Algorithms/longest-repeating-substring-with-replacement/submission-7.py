class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hmap={}
        l=0
        maxi=0
        for r in range(len(s)):
            hmap[s[r]]=hmap.get(s[r],0)+1

            if(r-l+1)-max(hmap.values())<=k:
                maxi=max(maxi,r-l+1)
            
            if (r-l+1)-max(hmap.values())>k:
                hmap[s[l]]-=1

                if hmap[s[l]]==0:
                    del hmap[s[l]]
                
                l+=1
        
        return maxi
            