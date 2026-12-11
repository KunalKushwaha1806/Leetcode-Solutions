class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        j = 0
        for ch in s:
            while j < m and t[j] != ch:
                j += 1
            if j == m:
                break
            j += 1
        else:
            return True
        pref = [m] * n
        idx = 0
        for i in range(n):
            if i > 0:
                if pref[i - 1] == m:
                    break
                idx = pref[i - 1] + 1
            while idx < m and t[idx] != s[i]:
                idx += 1
            if idx < m:
                pref[i] = idx
            else:
                break
        suff = [-1] * n
        idx = m - 1
        for i in range(n - 1, -1, -1):
            if i < n - 1:
                if suff[i + 1] == -1:
                    break
                idx = suff[i + 1] - 1
            while idx >= 0 and t[idx] != s[i]:
                idx -= 1
            if idx >= 0:
                suff[i] = idx
            else:
                break
        for i in range(n):
            left_last = -1 if i == 0 else pref[i - 1]
            right_first = m if i == n - 1 else suff[i + 1]
            if left_last != m and right_first != -1 and left_last + 1 < right_first:
                return True
        return False