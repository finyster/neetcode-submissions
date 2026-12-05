class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {'+', '-', '*', '/'}
        stk = []

        for token in tokens:
            if token not in operators:
                stk.append(int(token))
            else:
                if stk and len(stk) >= 2:
                    b = stk.pop()
                    a = stk.pop()
                    if token == '+':
                        stk.append(a + b)
                    if token == '-':
                        stk.append(a - b)
                    if token == '*':
                        stk.append(a * b)
                    if token == '/':
                        stk.append(int(a / b))
                else:
                    return False
            
        return stk[0]