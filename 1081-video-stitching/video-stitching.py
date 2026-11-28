class Solution:
    def videoStitching(self, clips: list[list[int]], time: int) -> int:
        clips.sort()
        i = 0
        current_end = 0
        max_end = 0
        count = 0

        while current_end < time: 
            if i == len(clips) or clips[i][0] > current_end: 
                return -1
            
            # max_end = current_end 

            while i < len(clips) and clips[i][0] <= current_end: 
                max_end = max(max_end, clips[i][1])
                i += 1
            current_end = max_end 
            count += 1
        
        return count
