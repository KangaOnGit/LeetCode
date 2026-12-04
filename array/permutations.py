class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        """
        This is not that hard if you realize
            Every number in nums will appear in the 0th idx 
            -> Outer for loop that has [num] as starting point

                Then the inner loop will loop through every number not already in lst
                    and append to the lst
                    then pop (to revert to original state)
        """
        res = []

        def backtrack(lst):
            nonlocal res

            if len(lst) == len(nums):
                res.append(lst.copy())
                return

            for idx in range(len(nums)):
                if nums[idx] not in lst:
                    lst.append(nums[idx])
                    backtrack(lst)

                    lst.pop()

        for num in nums:
            backtrack([num])

        return res