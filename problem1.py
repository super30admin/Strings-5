# problem 1
# The read4 API is already defined for you.
# def read4(buf4: List[str]) -> int:

class Solution:
    def __init__(self):
        self.buf4 = [''] * 4
        self.buf4Idx = 0
        self.buf4Size = 0

    def read(self, buf: List[str], n: int) -> int:
        idx = 0
        while idx < n:
            if self.buf4Idx < self.buf4Size:
                buf[idx] = self.buf4[self.buf4Idx]
                idx += 1
                self.buf4Idx += 1
            else:
                self.buf4Size = read4(self.buf4)
                if self.buf4Size == 0:
                    break
                self.buf4Idx = 0

        return idx