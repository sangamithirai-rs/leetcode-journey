class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        numss= set(nums)
        if len(nums)==len(numss):
            if set(nums)==len(numss):
                return False
            return False

        else:
            return True
        