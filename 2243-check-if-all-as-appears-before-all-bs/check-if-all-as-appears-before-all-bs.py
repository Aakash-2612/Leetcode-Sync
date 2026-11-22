class Solution(object):
    def checkString(self, s):
        """
        :type s: str
        :rtype: bool
        """
        if 'b' not in s:
            return True
        else:
            val = s.index('b')
            for i in range(val, len(s)):
                if s[i] == 'a':
                    return False

        return True