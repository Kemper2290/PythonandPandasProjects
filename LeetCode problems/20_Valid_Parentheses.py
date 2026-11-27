
'''
Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.

An input string is valid if:

Open brackets must be closed by the same type of brackets.
Open brackets must be closed in the correct order.
Every close bracket has a corresponding open bracket of the same type.

Example 1:
Input: s = "()"
Output: true

Example 2:
Input: s = "()[]{}"
Output: true

Example 3:
Input: s = "(]"
Output: false

'''



class Solution:
    def isValid(self, s: str) -> bool:
        # example: "({[]})"
        stack = []
        dict = {")":"(",
                "]":"[",
                '}':'{'}
        for char in s:
            if char in dict: # check if char is in dict to see if its a close brack
                if stack and stack[-1] == dict[char]: #checks if stack is empty and if stack[-1] is equla to value in dict
                    stack.pop() #deletes last item added to stack to work down list
                else:
                    return False #returns false
            else:
                stack.append(char)

        return not stack #returns true if stack is empty






solver = Solution()
string = "({[]})"
result = solver.isValid(string)
print(result)






'''
class Solution:
    def isValid(self, s: str) -> bool:
        list_string = list(s)
        print(list_string)
        result = []
        dict = {'(':')',')':'(','[':']',']':'[','{':'}','}':'{'}
        print(len(list_string))

        i=0
        while i < (len(list_string)-1):
            print('i: ',i)
            a = list_string[i]
            b = list_string[i+1]
            print('list_string: ',list_string[i+1],'dict: ',dict[list_string[i]])
            if list_string[i+1] == dict[list_string[i]]:
                print('closed')
                i = i+2
            else:
                print('not closed')
                return False



        return True
'''



'''
class Solution:
    def isValid(self, s: str) -> bool:
        list_string = list(s)
        print(list_string)
        result = []
        dict = {'(':')',')':'(','[':']',']':'[','{':'}','}':'{'}
        print(len(list_string))

        i=0
        a = 1
        while i < len(list_string)/2:
            print('i: ',i)

            print('a: ',a)
            iter = (len(list_string)) - a
            print('iter: ',iter)
            if list_string[i] == dict[list_string[iter]]:
                print('continue')
                i = i+1
                a = a+1
            else:
                print('False')
                return False


        return True


'''
