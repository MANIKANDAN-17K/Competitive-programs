class Solution:
    def resultingString(self, s: str) -> str:
        stack = bytearray()
        for x in s.encode():
            if stack and (stack[-1] - x) % 26 in (1, 25):
                stack.pop()
            else:
                stack.append(x)
        return stack.decode()
        
