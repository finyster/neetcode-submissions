class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            '(': 1,
            '[': 2,
            '{': 3,
            ')': 4,
            ']': 5,
            '}': 6
        }

        if s[0] == ')' or s[0] == ']' or s[0] == '}':
            return False

        for char in s:
            if char == '(' or char == '[' or char == '{':
                stack.append(char)
            if char == ')' or char == ']' or char == '}':
                if not stack:
                    return False
                if (pairs[stack[-1]] + 3) == (pairs[char]):
                    stack.pop()
                else:
                    return False
        
        if stack:
            return False
            
        return True
