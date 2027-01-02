class Solution:
    def secondHighest(self, s: str) -> int:
        ans=-1
        maxi=-1
        for char in s:
            if not char.isalpha():
                if int(char)>maxi:
                    ans=maxi
                    maxi=int(char)
                elif maxi>int(char)>ans:
                    ans=int(char)
        return ans

        