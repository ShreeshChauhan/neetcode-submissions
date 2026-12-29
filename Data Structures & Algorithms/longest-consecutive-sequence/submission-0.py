class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        a = set(nums)
        longest = 0
        for num in a:
            if ( num-1 not in a):
                count = 1
                while num+1 in a:
                    num+=1
                    count+=1
                
                longest = max(count,longest)
                

        return longest
