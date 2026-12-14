# Missing Characters in Panagram


class Solution:
    def missingPanagram(self, s):
        m = []
        s_lower = s.lower()
        ch = "abcdefghijklmnopqrstuvwxyz"
        for i in ch:
            if i not in s_lower:
                m.append(i)
        if len(m) == 0:
            return "-1"
        return "".join(m)
