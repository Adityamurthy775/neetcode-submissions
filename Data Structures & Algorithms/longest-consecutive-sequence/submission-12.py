class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longets=0
        nums=set(nums)
        for i in nums:
            if i-1 not in nums:
                lenght=0
                while i+lenght in nums:
                    lenght+=1
                longets=max(longets,lenght)
        return longets

        