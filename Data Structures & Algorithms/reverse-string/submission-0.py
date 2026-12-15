class Solution:
    def reverseString(self, nums):
        n=len(nums)
        i=n-1
        res=[]
        while i>=0:
            res.append(nums[i])
            i-=1
        nums[:] = res
        


        
        