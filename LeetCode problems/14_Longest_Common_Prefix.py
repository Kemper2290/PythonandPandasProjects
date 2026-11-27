
'''
Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string "".



Example 1:
Input: strs = ["flower","flow","flight"]
Output: "fl"

Example 2:
Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings.


Constraints:

1 <= strs.length <= 200
0 <= strs[i].length <= 200
strs[i] consists of only lowercase English letters if it is non-empty.


'''





class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        print('the string ',strs)
        #strs = sorted(strs,key=len)
        strs = sorted(strs,key=str.lower)
        print('sorted strs: ',strs)
        long = strs[-1]
        short = strs[0]
        print('longest word: ',long,'shortest word: ',short)
        prefix = []

        #check for prefix in list of strings
        for i in range(len(short)):
            if short[i] == long[i]:
                prefix.append(short[i])
            elif short[i] != long[i]:
                print('no match')
                break
        print('prerepeating prefix: ', prefix)
        print('prerepeating len(prefix) ',len(prefix))


        # check that the prefix works for all by reiterating





        result = ''.join(prefix)

        return result




solver = Solution()
#strs = ["flower","flow","flight"]
strs = ["abab","aba","abc"] # for repeating pattern
result = solver.longestCommonPrefix(strs)




'''
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        print('the string ',strs)
        strs = sorted(strs,key=len)
        print('sorted string: ',strs)
        before = list(strs[0])
        print('before string list',before)
        #current = []
        longest = max(strs,key=len)
        print('longest is: ',longest, len(longest))
        prefix = []
        prev_prefix = []
        i = 1
        while i < len(strs):
            #current.clear()
            print('this is i: ',i)
            #current.append(list(strs[i]))
            current = list(strs[i])
            print('before list' , before)
            print('current list', current)
            j=0
            print('len(min(before)): ',len(min(before)))
            while j < len(before):
                if before[j] == current[j]:
                    prefix.append(before[j])
                    print('append')
                elif before[j] != current[j]:
                    print('break')
                    break
                j = j+1

            print('prefix list', prefix)


            before = list(strs[i])
            i = i + 1


'''










