# Approach:
# I used a buffer to store the characters returned by read4.
# Each time read() is called, I take characters from the buffer until I get n characters or reach the end of the file.
# I keep track of the unused characters so they can be used in the next read() call.

class Solution:
    def __init__(self):
        self.buffer = [''] * 4
        self.pointer = 0
        self.count = 0
        self.eof = False

    def read(self, buf, n):
        i = 0

        while i < n:
            if self.pointer == self.count:
                if self.eof:
                    break

                self.count = read4(self.buffer)
                self.pointer = 0

                if self.count < 4:
                    self.eof = True

                if self.count == 0:
                    break

            while i < n and self.pointer < self.count:
                buf[i] = self.buffer[self.pointer]
                i += 1
                self.pointer += 1

        return i


# Time Complexity: O(n) for each read() call
# Space Complexity: O(1)