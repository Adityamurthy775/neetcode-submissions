class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        condition=len(nums)//3
        counter=Counter(nums)
        res=[]
        for val,freq in counter.items():
            if freq>condition:
                res.append(val)
        return res
        