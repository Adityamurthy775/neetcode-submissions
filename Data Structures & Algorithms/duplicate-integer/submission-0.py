class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count=0
        for i in nums:
            if nums.count(i)>1:
                count=count+1
        if count == 0:
            return False
        else:
            return True
