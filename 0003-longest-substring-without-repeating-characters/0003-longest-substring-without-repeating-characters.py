class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        distinct = len(set(s))
        last = [-1] * 128
        start = best = 0
        for i, c in enumerate(s):
            code = ord(c)
            if last[code] >= start:
                start = last[code] + 1
                if best >= n - start:
                    break
            last[code] = i
            if i - start + 1 > best:
                best = i - start + 1
                if best == distinct:
                    break
        return best