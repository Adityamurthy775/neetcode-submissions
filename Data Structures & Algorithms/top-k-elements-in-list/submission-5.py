class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter=Counter(nums)
        n=len(nums)
        bucket=[[] for _ in range(n+1)]
        for num,freq in counter.items():
            if bucket[freq]==0:
                bucket[freq]=num
            bucket[freq].append(num)
        res=[]
        for num in range(len(bucket)-1,-1,-1):
            if bucket[num]:
                res.extend(bucket[num])
            if len(res)==k:
                break
        return res
            