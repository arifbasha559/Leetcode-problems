class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq={}
        for num in nums:
            freq[num]=freq.get(num,0)+1
        res=0
        va=0
        for val,count in freq.items():
            temp=res
            res= max(res,count)
            if res==temp:
                continue
            va=val
        return va