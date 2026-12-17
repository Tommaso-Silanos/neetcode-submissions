class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        close_to_open = {")": "(", "]": "[", "}": "{"}

        for c in s:
            if c in close_to_open:
                # Must match the most recent open bracket on top of the stack
                if stack and stack[-1] == close_to_open[c]:
                    stack.pop()
                else:
                    return False
            else:
                # It's an open bracket: push it onto the stack
                stack.append(c)

        # Valid only if every open bracket was closed
        return not stack