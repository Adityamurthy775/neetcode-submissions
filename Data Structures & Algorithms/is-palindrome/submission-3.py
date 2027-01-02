class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstr=""

        for ch in s:
            if ch.isalnum():
                newstr+=ch.lower()
        l,r=0,len(newstr)-1

        while l<r:
            if newstr[l]!=newstr[r]:
                return False
            l+=1
            r-=1
        return True