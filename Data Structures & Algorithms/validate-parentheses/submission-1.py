class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for item in s:
            if item in "({[":
                stack.append(item)
            elif stack and item == ")" and stack[-1] == "(":
                stack.pop()
            elif stack and item == "}" and stack[-1] == "{":
                stack.pop()
            elif stack and item == "]" and stack[-1] == "[":
                stack.pop()
            else:
                return False
            
        if len(stack) > 0:
            return False 
        else :
            return True
