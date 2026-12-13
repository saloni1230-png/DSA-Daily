class Solution {
    public boolean isMatch(String s, String p) {
        int i = 0, j = 0;
        int star = -1, match = 0;
        int n = s.length(), m = p.length();

        while (i < n) {
            if (j < m && (p.charAt(j) == '?' || p.charAt(j) == s.charAt(i))) {
                i++;
                j++;
            } else if (j < m && p.charAt(j) == '*') {
                star = j;      // remember star position
                match = i;     // remember where in s it started matching
                j++;           // first try: star matches empty
            } else if (star != -1) {
                j = star + 1;  // backtrack: star absorbs one more char
                match++;
                i = match;
            } else {
                return false;
            }
        }

        while (j < m && p.charAt(j) == '*') j++;
        return j == m;
    }
}