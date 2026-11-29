class Solution:
    def jump(self, nums: List[int]) -> int:
        current_reach, next_reach = 0, 0
        i, count = 0, 0

        while current_reach < len(nums) - 1:
            while i <= current_reach: 
                next_reach = max(next_reach, i + nums[i])
                i += 1
            
            current_reach = next_reach 
            count += 1
            
        return count


        