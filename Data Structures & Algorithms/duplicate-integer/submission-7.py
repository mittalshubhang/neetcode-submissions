class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        x = dict()
        for i in nums:
            if i in x:
                return True
            else:
                x[i] = 0
            
        return False