class Solution(object):
    def isValid(self, s):
        stack = []
        matching_open = {")": "(", "]": "[", "}": "{"}

        for ch in s:
            if ch in "([{":
                stack.append(ch)
            else:
                if not stack or stack[-1] != matching_open[ch]:
                    return False
                stack.pop()

        return not stack