class Solution:
    def jump(self, nums: List[int]) -> int:
        current_end, max_end = 0, 0
        i, count = 0, 0

        while current_end < len(nums) - 1:
            while i <= current_end: 
                max_end = max(max_end, i + nums[i])
                i += 1
            
            current_end = max_end 
            count += 1
            
        return count


        