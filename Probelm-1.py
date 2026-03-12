# Time Complexity : O(N)  # Each character is read once
# Space Complexity : O(1) # Only constant buffer storage
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No

# Explanation:
# read4() reads up to 4 characters each time.
# Since read() can be called multiple times, we need to store extra characters.
# Maintain an internal buffer to hold leftover characters from read4().
# Use pointer indices to track unread characters in the buffer.

class Solution:
    
    def __init__(self):
        self.buffer = [''] * 4
        self.ptr = 0
        self.count = 0

    def read(self, buf: List[str], n: int) -> int:
        
        idx = 0
        
        while idx < n:
            
            if self.ptr == self.count:
                self.count = read4(self.buffer)
                self.ptr = 0
                
                if self.count == 0:
                    break
            
            while idx < n and self.ptr < self.count:
                buf[idx] = self.buffer[self.ptr]
                idx += 1
                self.ptr += 1
        
        return idx