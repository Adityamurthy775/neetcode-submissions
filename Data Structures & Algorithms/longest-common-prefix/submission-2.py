class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        min_len=float('inf')
        i=0
        for st in strs:
            min_len=min(min_len,len(st))
        while i < min_len:
            for s in strs:
                if s[i]!=strs[0][i]:
                    return s[:i]
            i+=1
        return strs[0][:i]
        