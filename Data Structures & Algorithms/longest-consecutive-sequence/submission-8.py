class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums=set(nums)
        longest=0
        for i in nums:
            #check if start of sequence
            if (i-1) not in nums:
                lenght=0
                while (i+lenght) in nums:
                    lenght+=1
                longest=max(longest,lenght)
        return longest