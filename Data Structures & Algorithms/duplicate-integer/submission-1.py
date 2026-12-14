class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        new_set = set()
        for x in range(len(nums)):
            if nums[x] not in new_set:
                new_set.add(nums[x])
            else:
                return True
        return False