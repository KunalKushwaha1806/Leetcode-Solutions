class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d = {}
        for word in arr:
            d[word] = d.get(word, 0) + 1

        distinct_seen = 0
        for word in arr:
            if d[word] == 1:
                distinct_seen += 1
                if distinct_seen == k:
                    return word

        return ""