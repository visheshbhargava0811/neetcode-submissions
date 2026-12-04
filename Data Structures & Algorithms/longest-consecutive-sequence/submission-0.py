class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        output = 0
        set_nums = set(nums)

        for num in set_nums:
            if num - 1 not in set_nums:
                next_num = num + 1
                count = 1
                while next_num in set_nums:
                    count +=1
                    next_num += 1
                output = max(count , output)
        return output

        