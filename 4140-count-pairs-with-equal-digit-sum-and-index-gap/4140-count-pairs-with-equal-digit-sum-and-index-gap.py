from collections import defaultdict 
class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        n=len(nums)
        gap=max(1,d)
        if gap>= n:
            return 0
        def digit(x):
            s=0
            while x>0:
                s+=x%10
                x//=10
            return s

        dict1=defaultdict(int)
        ans=0
        for j in range(gap,n):
            dict1[digit(nums[j-gap])]+=1
            ans+=dict1[digit(nums[j])]
        return ans