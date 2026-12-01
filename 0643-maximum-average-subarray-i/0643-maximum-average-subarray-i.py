class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        t=sum(nums[:k])
        max1=t
        for i in range(k,len(nums)):
            t+=nums[i]-nums[i-k]
            max1=max(max1,t)
        return max1/k
        