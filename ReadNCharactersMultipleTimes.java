// Time Complexity : O(n)
// Space Complexity : O(1)
// Did this code successfully run on Leetcode : yes
// Any problem you faced while coding this : no

// Your code here along with comments explaining your approach
/*
We maintain an internal buffer array to store the characters we read from read4 call.If anything is left in it,
we consume it to before calling it again.We do this process until there are no more characters left.
 */
/**
 * The read4 API is defined in the parent class Reader4.
 *     int read4(char[] buf4);
 */

public class Solution extends Reader4 {
    /**
     * @param buf Destination buffer
     * @param n   Number of characters to read
     * @return    The number of actual characters read
     */
    char[] buf4 = new char[4];
    int bufIdx = 0;
    int bufSize = 0;

    public int read(char[] buf, int n) {
        int idx = 0;

        while(idx < n) {
            if(bufIdx < bufSize) {
                buf[idx] = buf4[bufIdx];
                idx++;
                bufIdx++;
            }
            else {
                bufSize = read4(buf4);
                if(bufSize == 0)
                    break;
                bufIdx = 0;
            }
        }
        return idx;
    }
}
