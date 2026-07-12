class Solution:
    def isValid(self, s: str) -> bool:
        l = []
        count = 0
        h = {"}":"{", "]":"[", ")":"("}
        for c in s:
            if c in h.keys():
                if l and l.pop() == h[c]:
                    continue
                else:
                    return False
            else:
                l.append(c)
                count += 1

        return True and count == len(s)/2