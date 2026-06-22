class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        Iterate over list looking on index and value
        Calculate expected 2nd number based on target and current
        Check if we encountered that number before
        Return answer if we did
        Save value to dictionary with index as value
        Return answer if we out of options
        """
        seen = {}

        for i, y in enumerate(nums):
            x = target - y
            if x in seen:
                return [seen[x], i]
            seen[y] = i

        return []