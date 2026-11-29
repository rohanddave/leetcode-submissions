class Solution:
    def canJump(self, nums: list[int]) -> bool:
        max_end = 0

        for i, jump in enumerate(nums): 
            if i > max_end:
                return False 
            
            max_end = max(max_end, i + jump)
        return True
            
        