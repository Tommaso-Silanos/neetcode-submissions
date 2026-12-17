class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        res=[]
        final=[]
        seen=set()
        for row in grid:
            for k in row:
                res.append(k)
        res.sort()
        for i in range(len(res)):
            for j in range(i+1, len(res)):
                if res[i]==res[j] and res[i]:
                    final.append(res[i])
        l=0
        while l<len(res)-1:
            if res[l]!=res[l+1] and res[l]+1!=res[l+1]:
                final.append(res[l]+1)
            l+=1
        g=len(res)-1
        if len(final)==1:
            if res[0]!=1:
                final.append(1)
            else:
                final.append(res[g]+1)
        return final
        


        


        