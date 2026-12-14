class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        matching_map={')':'(','}':'{',']':'['}
        for char in s:
            if char in matching_map :
                top_element=stack.pop() if stack else '#'
                if matching_map [char] != top_element:
                    return False

            else :
                stack.append(char)
        return len(stack)==0
