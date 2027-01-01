class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums.sort()
        seen=set(nums)
        min=1
        while True:
            if min in seen:
                min+=1
            else:
                break
        return min

        
        