class Solution:
    def videoStitching(self, clips: list[list[int]], time: int) -> int:
        clips.sort(key=lambda x: (x[0], -x[1]))
        i = 0
        current_end = 0
        max_end = 0
        count = 0

        while current_end < time: 
            while i < len(clips) and clips[i][0] <= current_end:
                max_end = max(max_end, clips[i][1])
                i += 1
            
            if max_end == current_end: 
                return -1

            count += 1
            current_end = max_end 
        
        return count
