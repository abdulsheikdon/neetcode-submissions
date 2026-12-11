class Solution:
    def isValid(self, s: str) -> bool:
        
        openbracket = {"(", "{", "["}
        closedbracket = {")", "}", "]"}
        stack = []
        pairs = {")":"(", "}":"{", "]":"["}

        for bracket in s:
            if bracket in openbracket:
                stack.append(bracket)
            #this if condition needs to compare brackets
            if bracket in closedbracket:
                if not stack or stack.pop() != pairs[bracket]:
                    return False
        
        return not stack
