import collections
from typing import List
# The read4 API is already defined for you.
def read4(buf4: List[str]) -> int: pass

# class Solution:
#     def __init__(self):
#         self.to_load = collections.deque()

#     def read(self, buf: List[str], n: int) -> int:
#         read_count = 0
#         buf4 = ['']*4
#         while read_count<n:
#             if len(self.to_load)>0:
#                 buf[read_count] = self.to_load.popleft()
#                 read_count+=1
#             else:
#                 for i in range(read4(buf4)):
#                     self.to_load.append(buf4[i])
#                 if len(self.to_load) == 0:
#                     break
#         return read_count

# read4(buf4) is assumed provided

class Solution:
    def __init__(self):
        # buffer for the extra characters
        self.buf4 = [''] * 4
        # current index in buf4
        self.buf4_pos = 0
        # how many valid chars are in buf4
        self.buf4_size = 0

    def read(self, buf: List[str], n: int) -> int:
        # total chars we have copied into buf
        total_read = 0

        # First, consume leftover in buf4
        while total_read < n and self.buf4_pos < self.buf4_size:
            buf[total_read] = self.buf4[self.buf4_pos]
            self.buf4_pos += 1
            total_read += 1

        # Now, while we still need more and it's not EOF
        while total_read < n:
            # Refill buf4 from read4
            self.buf4_size = read4(self.buf4)
            self.buf4_pos = 0

            # If read4 returned 0 => no more chars
            if self.buf4_size == 0:
                break

            # Copy from buf4 until either buf4 exhausted or we've got n characters
            while total_read < n and self.buf4_pos < self.buf4_size:
                buf[total_read] = self.buf4[self.buf4_pos]
                self.buf4_pos += 1
                total_read += 1

        return total_read




        