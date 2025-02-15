// Approach : Intution of having the read4 buffer4 in global scope across all the function calls (queries) because file pointer will be going away.
// Time : O(1) // if n <4 (ideal case) we only call read4 API once  + O(n) to copy the characters to O/P buffer
// Time : O(n/4) // if n > 4 (worst case) we call read4 API multiple times + O(n) to copy the characters to O/P buffer
// Space : 
/**
 * The read4 API is defined in the parent class Reader4.
 * int read4(char[] buf4);
 */

public class Solution extends Reader4 {
    /**
     * @param buf Destination buffer
     * @param n   Number of characters to read
     * @return The number of actual characters read
     */
    char[] buf4 = new char[4];
    int buf4Idx;
    int buf4Size;

    public int read(char[] buf, int n) {
        int idx =0; // to read the characters on O/P buffer given n times
        while(idx < n){
            if(buf4Idx < buf4Size){
                // we have to read it from read4 buffer and copy to O/P buffer
                buf[idx] = buf4[buf4Idx];
                idx++;
                buf4Idx++;
            } else{
                buf4Size = read4(buf4); // returns the no of chacrters implies the buf4Size
                if(buf4Size == 0) break; // means nothing is read from the file implies we alread read all the chacrters
                buf4Idx = 0; // reset the buf4Idx to zero to start reading it again for next queries.
            }
        }
        return idx;
    }
}