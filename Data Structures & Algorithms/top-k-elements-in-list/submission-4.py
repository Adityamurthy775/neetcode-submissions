class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n=len(nums)
        bucket = [[] for _ in range(n + 1)]

        counter=Counter(nums)
        for key,value in counter.items():
            if bucket[value]==0:
                bucket[value]=key
            else:
                bucket[value].append(key)
        res=[]
        for i in range(n,-1,-1):
            if bucket[i]!=0:
                res.extend(bucket[i])
            if len(res)==k:
                break
        return res