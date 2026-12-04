class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        """
        Similar to the Permutations one but this time you just append   
            With condition that the sorted(lst) is not already on there

        Actually, you don't even have to check if sorted(lst) is already on there
            if you sort nums first

        If the current num is the same as the num before it (nums[idx] == nums[idx - 1])
            We can safely skip it because we have already gotten all of the subsets
                for that number with all the other numbers in nums
        """
        nums.sort()
        res = []

        def backtrack(lst, idx):
            res.append(lst.copy())

            for i in range(idx, len(nums)):
                if i > idx and nums[i] == nums[i - 1]:
                    continue

                lst.append(nums[i])
                backtrack(lst, i + 1)
                lst.pop()

        backtrack([], 0)
        return res