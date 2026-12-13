class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_index={}
        left=0
        max_length=0
        for right in range(len(s)):
            current_char=s[right]
            if current_char in char_index and char_index[current_char] >= left:
                # Window ki shuruat ko purane duplicate ke ek kadam aage khiska dein
                left = char_index[current_char] + 1
                
            # Hash map mein character ka latest index save/update karein
            char_index[current_char] = right
            
            # Current window ki length nikaalein aur max_length ko update karein
            current_window_length = right - left + 1
            max_length = max(max_length, current_window_length)
            
        return max_length
        