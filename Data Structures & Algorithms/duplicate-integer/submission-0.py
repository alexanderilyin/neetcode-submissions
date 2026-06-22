class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        c = Counter()
        for n in nums:
            c[n] += 1
            if c[n] > 1:
                return True
        return False
